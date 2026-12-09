//! Reflected slices (Advanced DR Bounding, "add +2 per reflected slice"): the reading of an HTR state
//! (`Model::hrefl`), the rules file that has them (rules_1209.tsv: the doc's bounds of 9 Dec 2026, three lines per
//! case) and what `drvar metaannot` prints.
use drvar::annot::Annotator;
use drvar::core::{parse_moves, St};
use drvar::meta::Ctx;
use drvar::model::{word, Model, KIND_NAME, LC};
use drvar::tuple::load_rules_text;
use std::sync::OnceLock;

const CASES: &str = include_str!("../../data/cases216.tsv");
/// one line per case: the doc's bounds of 23 Nov 2026, without the reflected slices
const PLAIN: &str = include_str!("../../out/meta/rules_1123.tsv");
/// three lines per case: the doc's bounds of 9 Dec 2026 with 0, 1 and 2 reflected slices
const REFL: &str = include_str!("../../out/meta/rules_1209.tsv");
/// columns of the rules files
const SIMPLE: usize = 0;
const CCA: usize = 1;
const COMP: usize = 2;
const CELL_MIN: usize = 3;

fn model() -> &'static Model {
    static MD: OnceLock<Model> = OnceLock::new();
    MD.get_or_init(|| {
        let mut md = Model::from_text(CASES, Vec::new());
        md.leave_slice_search();
        md
    })
}

fn moves(s: &str) -> Vec<usize> {
    parse_moves(s.as_bytes(), 64).unwrap()
}

/// The HTR state the path `path` ends on from the DR `scramble` (both in DR moves).
fn htr_after(md: &Model, scramble: &str, path: &str) -> u32 {
    let end: St = moves(path).iter().fold(word(&moves(scramble)), |s, &mv| s.apply_move(mv));
    md.hg.get(&end).expect("the path ends on an HTR state")
}

fn rules<'a>(md: &'a Model, txt: &str) -> Ctx<'a> {
    let mut cx = Ctx::new(md);
    load_rules_text(&mut cx, txt, "test rules");
    cx
}

/// The doc's 4b2 example with a reflected slice.  Its 9-move solution is `B2 U2 R2 L2 U' F2 U' R2 U2`; the variant
/// `F2 U L2 F2 R2 F2 R2 U'` reaches HTR with "RV (good/reflected) and FH (good)" and "a +0+4(+2) penalty and a
/// 12-move solution (F2 U L2 F2 R2 F2 R2 U' R2 D2 F2 B2)".
const DOC_DR: &str = "U2 R2 U F2 U L2 R2 U2 B2";
const DOC_PATH: &str = "F2 U L2 F2 R2 F2 R2 U'";

#[test]
fn doc_example_reflected_r_slice() {
    let md = model();
    let z = htr_after(md, DOC_DR, DOC_PATH);
    let cs = &md.cases[md.hcase[z as usize] as usize];
    assert_eq!((KIND_NAME[cs.kind as usize], cs.fe, cs.re, cs.bad(), cs.fr), ("R-V", 0, 2, 0, 0), "RV corners, FH and RV edges, no bad slice");
    assert_eq!(md.hrefl[z as usize], 0b10, "the R slice is reflected, the F slice is not");
    // the finish is R2 D2 F2 B2: 4 moves, 2 of them the corners' (RV), so N = 2
    assert_eq!(md.fin[z as usize] - LC[cs.kind as usize], 2);
    assert_eq!(rules(md, PLAIN).n_of(z)[CCA], 0, "without the reflected slices the bound is +0");
    assert_eq!(rules(md, REFL).n_of(z)[CCA], 2, "with them it is +2");
}

/// The same trigger on the doc's neighbouring example, `F2 U L2 F2 R2 F2 R2 U' R2 U2`: "RV (good) and FH (good), so
/// we continue directly to HTR".
#[test]
fn doc_example_not_reflected() {
    let md = model();
    let z = htr_after(md, "U2 R2 U R2 F2 R2 F2 L2 U' F2", DOC_PATH);
    let cs = &md.cases[md.hcase[z as usize] as usize];
    assert_eq!((KIND_NAME[cs.kind as usize], cs.fe, cs.re, cs.bad()), ("R-V", 0, 2, 0));
    assert_eq!(md.hrefl[z as usize], 0);
    assert_eq!(md.fin[z as usize] - LC[cs.kind as usize], 0);
    assert_eq!(rules(md, REFL).n_of(z)[CCA], 0);
}

/// The corner-case-aware bound, the comprehensive bound and the fourth column (each cell's own shortest finish) are
/// floors: on each of the 663,552 HTR states they are at most the leave-slice finish minus the corner moves.  (The
/// simple bound is not looked at: the doc itself has it a move over in two cases.)  A reflected slice never lowers
/// a bound, and the simple bound does not look at reflected slices.
#[test]
fn bounds_are_floors_on_every_htr_state() {
    let md = model();
    let cx = rules(md, REFL);
    let plain = rules(md, PLAIN);
    let rows: Vec<Vec<u8>> = REFL.lines().map(|l| l.split('\t').map(|v| v.parse().unwrap()).collect()).collect();
    assert_eq!(rows.len(), 3 * md.cases.len(), "three lines per case");
    let (mut raised, mut reflected) = ([0usize; 4], 0usize);
    for z in 0..md.hg.st.len() as u32 {
        let c = md.hcase[z as usize] as usize;
        let cs = &md.cases[c];
        let pen = md.fin[z as usize] - LC[cs.kind as usize];
        let n = cx.n_of(z);
        let n0 = &rows[3 * c];
        for col in [CCA, COMP, CELL_MIN] {
            assert!(n[col] <= pen, "column {col} is over the finish of an HTR state of {}: +{} against +{pen}", cs.name(), n[col]);
            assert!(n[col] >= n0[col], "a reflected slice never lowers a bound");
            raised[col] += usize::from(n[col] > n0[col]);
        }
        assert_eq!(n[SIMPLE], plain.n_of(z)[SIMPLE], "the simple bound does not look at reflected slices");
        reflected += usize::from(md.hrefl[z as usize] != 0);
        if md.hrefl[z as usize] == 0 {
            assert_eq!(n[..], n0[..], "nothing reflected: the case's first line");
        }
    }
    assert!(raised[CCA] > 0 && raised[COMP] > 0 && raised[CELL_MIN] > 0 && raised.iter().all(|&r| r <= reflected), "{raised:?} raised of {reflected} with a reflected slice");
}

/// The corner-case-aware column is the doc's table of 9 Dec 2026, on every HTR state:
///
/// | bad slices | HH | RD (FD) | RV (FV) | DD |
/// |---|---|---|---|---|
/// | 0 | fr=0: +0, fr=1: +5, add +2 per reflected slice, max +7 | fr=0: +0 (DD: +1), fr=1: +3, add +2 if reflected | fr=0: +0 (VV: +1), fr=1: +1, add +2 if reflected | DV: +0, VV: +1, DD: +2 |
/// | 1 | fr=0: +3, fr=1: +5 | fr=0: +3, fr=1: +4 | fr=0: +3, fr=1: +2 | +3 |
/// | 2 | +6 | +5 | +5 | +5 |
///
/// but for one cell: HH, no bad slice, fr=1, one slice reflected, where the table's +7 is over a real finish
/// (`R2 U2 R2 U2 L2 U'` is solved by `U L2 U2 R2 U2 R2`: +5) and the rules file has +5.
#[test]
fn corner_case_aware_column_is_the_docs_table() {
    let md = model();
    let cx = rules(md, REFL);
    let (h, d, v) = (0u8, 1u8, 2u8);
    let mut lowered = 0usize;
    for z in 0..md.hg.st.len() as u32 {
        let cs = &md.cases[md.hcase[z as usize] as usize];
        let (bad, fr) = (cs.bad(), cs.fr == 1);
        let n = md.hrefl[z as usize].count_ones() as u8;
        // the edges of the slice that has no must-have pair (RD, RV: the F slice; FD, FV: the R slice)
        let other = match cs.kind {
            1 | 3 => cs.fe,
            2 | 4 => cs.re,
            _ => h,
        };
        let table = match (cs.kind, bad) {
            (0, 0) => (if fr { 5 } else { 0 } + 2 * n).min(7),
            (0, 1) => if fr { 5 } else { 3 },
            (0, _) => 6,
            (1 | 2, 0) => (if fr { 3 } else { u8::from(other == d) }) + 2 * n,
            (1 | 2, 1) => if fr { 4 } else { 3 },
            (3 | 4, 0) => (if fr { 1 } else { u8::from(other == v) }) + 2 * n,
            (3 | 4, 1) => if fr { 2 } else { 3 },
            (5, 0) => match (cs.fe, cs.re) {
                (1, 1) => 2,
                (2, 2) => 1,
                _ => 0,
            },
            (5, 1) => 3,
            _ => 5,
        };
        let want = if (cs.kind, bad, fr, n) == (0, 0, true, 1) {
            lowered += 1;
            assert_eq!(table, 7);
            5
        } else {
            table
        };
        assert_eq!(cx.n_of(z)[CCA], want, "{} with {n} reflected", cs.name());
    }
    assert_eq!(lowered, 3072, "HH, no bad slice, fr=1, one reflected slice");
}

/// A rules file with one line per case knows nothing of reflected slices: N is the case's, whatever the state.
#[test]
fn plain_rules_file_ignores_reflection() {
    let md = model();
    let cx = rules(md, PLAIN);
    let rows: Vec<Vec<u8>> = PLAIN.lines().map(|l| l.split('\t').map(|v| v.parse().unwrap()).collect()).collect();
    for z in 0..md.hg.st.len() as u32 {
        assert_eq!(cx.n_of(z).to_vec(), rows[md.hcase[z as usize] as usize]);
    }
}

/// What the examples print from: the line of the doc example's HTR names the reflected slice and has the +2.
#[test]
fn annotate_prints_the_reflected_slice() {
    let md = model();
    let out = Annotator::new(md, REFL, "test rules").annotate(DOC_DR, None, None, 1, 99, false);
    assert!(out.lines().next().unwrap().contains("\"t\":\"dr\"") && out.lines().next().unwrap().contains(",\"refl\":true,"), "the DR's line says the rules count reflected slices");
    let needle = format!("\"h\":\"{DOC_PATH}\"");
    let line = out.lines().find(|l| l.contains("\"t\":\"cls\"") && l.contains("\"side\":\"N\"") && l.contains(&needle)).expect("the doc's variant is one of the DR's HTRs");
    assert!(line.contains("\"hkind\":\"R-V\"") && line.contains("\"hfe\":\"H\"") && line.contains("\"hre\":\"V\""), "{}", &line[..line.len().min(900)]);
    assert!(line.contains("\"hbf\":false,\"hbr\":false,\"hrf\":false,\"hrr\":true"), "good slices, R reflected: {}", &line[..line.len().min(900)]);
    assert!(line.contains("\"hn\":[0,2,2,2]"), "N of the printed HTR, per column: {}", &line[..line.len().min(900)]);
    // the class's own bound (the smallest over its members) has the +2 as well
    assert!(line.contains("\"nb\":[0,2,2,2]"), "{}", &line[..line.len().min(900)]);
    // and with the plain file nothing is reflected in the bound, though the slice is still named
    let out0 = Annotator::new(md, PLAIN, "test rules").annotate(DOC_DR, None, None, 1, 99, false);
    let line0 = out0.lines().find(|l| l.contains("\"t\":\"cls\"") && l.contains("\"side\":\"N\"") && l.contains(&needle)).unwrap();
    assert!(line0.contains("\"hrr\":true") && line0.contains("\"hn\":[0,0,0,0]"), "{}", &line0[..line0.len().min(900)]);
    assert!(out0.lines().next().unwrap().contains(",\"refl\":false,"));
}

/// FNV-1a, 64 bits, of a text: the fingerprint `drvar metaannot` prints of its rules file.
fn fnv1a(txt: &str) -> u64 {
    txt.bytes().fold(0xcbf29ce484222325u64, |h, b| (h ^ u64::from(b)).wrapping_mul(0x100000001b3))
}

/// The DR's line ends with a fingerprint of the rules file's text, so that lines made with another table (the doc's
/// table has changed before) are not taken for lines made with this one.
#[test]
fn dr_line_carries_a_fingerprint_of_the_rules() {
    let md = model();
    assert_ne!(fnv1a(REFL), fnv1a(PLAIN));
    for txt in [REFL, PLAIN] {
        let out = Annotator::new(md, txt, "test rules").annotate(DOC_DR, None, None, 1, 99, true);
        let first = out.lines().next().unwrap();
        assert!(first.ends_with(&format!(",\"rules\":\"{:016x}\"}}", fnv1a(txt))), "{first}");
    }
}
