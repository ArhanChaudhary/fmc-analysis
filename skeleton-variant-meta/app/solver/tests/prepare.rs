//! cube.rs `prepare` on the example scrambles (skeleton-variant-meta/examples/data): each full scramble is read as a
//! DR on U/D whose state is the one of its `dr_scramble` (nissy's, made independently), and the DR word made for it
//! makes that state; the same scramble turned onto the F/B and the R/L axis is read back to it; non-DR scrambles are
//! refused.
use drvar::core::{parse_moves, St};
use svm_solver::cube::{prepare, rename, AXES};
use svm_solver::model;

/// `"key": "value"` of one JSON line (the data files hold plain strings).
fn field(line: &str, key: &str) -> String {
    let pat = format!("\"{key}\": \"");
    let i = line.find(&pat).unwrap_or_else(|| panic!("no {key} in {line}")) + pat.len();
    line[i..i + line[i..].find('"').unwrap()].to_string()
}

fn examples() -> Vec<(String, String, String)> {
    let dir = concat!(env!("CARGO_MANIFEST_DIR"), "/../../examples/data");
    ["scrambles.jsonl", "generated.jsonl"]
        .iter()
        .flat_map(|f| std::fs::read_to_string(format!("{dir}/{f}")).unwrap().lines().map(String::from).collect::<Vec<_>>())
        .map(|l| (field(&l, "id"), field(&l, "scramble"), field(&l, "dr_scramble")))
        .collect()
}

fn state(dr: &str) -> St {
    parse_moves(dr.as_bytes(), 64).unwrap().iter().fold(St::ID, |s, &m| s.apply_move(m))
}

#[test]
fn examples_read_as_their_dr() {
    let md = model();
    let ex = examples();
    assert_eq!(ex.len(), 61);
    for (id, scr, dr) in &ex {
        let p = prepare(md, scr).unwrap_or_else(|e| panic!("{id}: {e}"));
        assert_eq!(p.axis, "U/D", "{id}");
        assert_eq!(p.scramble, scr.split_whitespace().collect::<Vec<_>>().join(" "), "{id}");
        assert_eq!(p.st, state(dr), "{id}: not the state of its dr_scramble");
        assert_eq!(p.dr.iter().fold(St::ID, |s, &m| s.apply_move(m)), p.st, "{id}: DR word");
    }
}

#[test]
fn other_axes_are_turned_back() {
    let md = model();
    let faces = "URFDLB";
    for (id, scr, dr) in examples().iter().take(12) {
        for (axis, to) in AXES.iter().skip(1) {
            // the inverse renaming makes a DR on `axis` out of a DR on U/D
            let mut back = ['?'; 6];
            for (i, c) in to.chars().enumerate() {
                back[faces.find(c).unwrap()] = faces.as_bytes()[i] as char;
            }
            let there = rename(scr, &back.iter().collect::<String>());
            let p = prepare(md, &there).unwrap_or_else(|e| panic!("{id} on {axis}: {e}"));
            assert_eq!(p.axis, *axis, "{id}");
            assert_eq!(p.st, state(dr), "{id} on {axis}");
        }
    }
}

#[test]
fn non_dr_is_refused() {
    let md = model();
    for (scr, why) in [("R U R' U'", "not a DR"), ("R U", "not a DR"), ("R U F", "not a DR"), ("X R2", "not a face turn"), ("", "no moves")] {
        let e = prepare(md, scr).expect_err(scr);
        assert!(e.contains(why), "{scr}: {e}");
    }
    // DR scrambles in DR moves are read as they are, and a lone quarter turn of another axis is a DR on that axis
    for (scr, axis) in [("U R2 U'", "U/D"), ("R2 D' F2", "U/D"), ("D", "U/D"), ("R", "R/L"), ("F", "F/B")] {
        assert_eq!(prepare(md, scr).unwrap().axis, axis, "{scr}");
    }
}

