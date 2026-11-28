//! A pasted scramble to what the solver takes: the whole cube under any face turns (a cubie model in Kociemba's
//! conventions), whether it is a DR and on which axis, and the DR state as drtools' `St` with a DR-move word for it.
//!
//! The cubie model is Kociemba's: corners URF UFL ULB UBR DFR DLF DBL DRB, edges UR UF UL UB DR DF DL DB FR FL BL BR,
//! `cp[i]`/`ep[i]` the piece at position i, orientations relative to U/D (corners) and to Kociemba's edge convention.
//! In it, DR on U/D is exactly his phase-1 goal: every orientation 0 and the four E-slice edges in the E slice.
//!
//! drtools numbers the same positions its own way.  `C_POS`, `E_POS`, `S_POS` give, for each drtools position,
//! the Kociemba position it is; they were found by search against drtools' own move tables and are checked by the
//! tests (`maps_agree_with_drtools`), so a wrong entry cannot go unnoticed.
use drvar::core::{rank_perm, St, MOVE_FACE, MOVE_INV, MOVE_NAME, NMOVES};
use drvar::lsida::Lsida;
use drvar::model::Model;

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub struct Cubie {
    pub cp: [u8; 8],
    pub co: [u8; 8],
    pub ep: [u8; 12],
    pub eo: [u8; 12],
}

const ID: Cubie = Cubie { cp: [0, 1, 2, 3, 4, 5, 6, 7], co: [0; 8], ep: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], eo: [0; 12] };

/// The six quarter turns U R F D L B (clockwise), Kociemba's tables.
const BASIC: [Cubie; 6] = [
    Cubie { cp: [3, 0, 1, 2, 4, 5, 6, 7], co: [0; 8], ep: [3, 0, 1, 2, 4, 5, 6, 7, 8, 9, 10, 11], eo: [0; 12] },
    Cubie { cp: [4, 1, 2, 0, 7, 5, 6, 3], co: [2, 0, 0, 1, 1, 0, 0, 2], ep: [8, 1, 2, 3, 11, 5, 6, 7, 4, 9, 10, 0], eo: [0; 12] },
    Cubie {
        cp: [1, 5, 2, 3, 0, 4, 6, 7],
        co: [1, 2, 0, 0, 2, 1, 0, 0],
        ep: [0, 9, 2, 3, 4, 8, 6, 7, 1, 5, 10, 11],
        eo: [0, 1, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0],
    },
    Cubie { cp: [0, 1, 2, 3, 5, 6, 7, 4], co: [0; 8], ep: [0, 1, 2, 3, 5, 6, 7, 4, 8, 9, 10, 11], eo: [0; 12] },
    Cubie { cp: [0, 2, 6, 3, 4, 1, 5, 7], co: [0, 1, 2, 0, 0, 2, 1, 0], ep: [0, 1, 10, 3, 4, 5, 9, 7, 8, 2, 6, 11], eo: [0; 12] },
    Cubie {
        cp: [0, 1, 3, 7, 4, 5, 2, 6],
        co: [0, 0, 1, 2, 0, 0, 2, 1],
        ep: [0, 1, 2, 11, 4, 5, 6, 10, 8, 9, 3, 7],
        eo: [0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 1],
    },
];
const FACES: &str = "URFDLB";

impl Cubie {
    /// `self` then `m`.
    fn then(&self, m: &Cubie) -> Cubie {
        let mut r = ID;
        for i in 0..8 {
            r.cp[i] = self.cp[m.cp[i] as usize];
            r.co[i] = (self.co[m.cp[i] as usize] + m.co[i]) % 3;
        }
        for i in 0..12 {
            r.ep[i] = self.ep[m.ep[i] as usize];
            r.eo[i] = (self.eo[m.ep[i] as usize] + m.eo[i]) % 2;
        }
        r
    }

    /// DR on U/D: Kociemba's phase-1 goal.
    pub fn is_dr(&self) -> bool {
        self.co.iter().all(|&o| o == 0) && self.eo.iter().all(|&o| o == 0) && self.ep[8..].iter().all(|&e| e >= 8)
    }
}

/// Face turns (U R F D L B, each plain, 2 or '; ’ is read as ') -> (face, quarter turns).
pub fn parse(scramble: &str) -> Result<Vec<(usize, usize)>, String> {
    scramble
        .replace(['’', '‘'], "'")
        .split_whitespace()
        .map(|t| {
            let mut ch = t.chars();
            let f = ch.next().and_then(|c| FACES.find(c)).ok_or_else(|| format!("not a face turn: {t}"))?;
            let n = match ch.as_str() {
                "" => 1,
                "2" => 2,
                "'" | "2'" => 3,
                _ => return Err(format!("not a face turn: {t}")),
            };
            Ok((f, n))
        })
        .collect()
}

pub fn apply(c: &Cubie, turns: &[(usize, usize)]) -> Cubie {
    turns.iter().fold(*c, |s, &(f, n)| (0..n).fold(s, |t, _| t.then(&BASIC[f])))
}

/// The three ways to put an axis on U/D: as it is, and two cube rotations written as renamings of the faces of a
/// scramble (x: F B U D -> U D B F; z': R L U D -> U D L R).  A renaming by a rotation keeps turn directions.
pub const AXES: [(&str, &str); 3] = [("U/D", "URFDLB"), ("F/B", "BRUFLD"), ("R/L", "LUFRDB")];

/// `scramble` with its faces renamed: face FACES[i] becomes `to[i]`.
pub fn rename(scramble: &str, to: &str) -> String {
    let to: Vec<char> = to.chars().collect();
    scramble.chars().map(|c| FACES.find(c).map_or(c, |i| to[i])).collect()
}

/// For each drtools corner position, the Kociemba corner position (found and checked by the tests).
pub const C_POS: [u8; 8] = [0, 1, 2, 3, 4, 5, 6, 7];
/// ... U/D-layer edge positions (Kociemba 0..8).
pub const E_POS: [u8; 8] = [1, 2, 3, 0, 5, 6, 7, 4];
/// ... E-slice edge positions (Kociemba 8..12, given as 0..4).
pub const S_POS: [u8; 4] = [0, 1, 2, 3];

/// The DR state of a cube in DR on U/D, in drtools' numbering: the piece at drtools position p is the one at
/// Kociemba position POS[p], named by its home's drtools position.
pub fn to_st(c: &Cubie) -> St {
    let inv = |pos: &[u8]| {
        let mut r = vec![0u8; pos.len()];
        for (p, &k) in pos.iter().enumerate() {
            r[k as usize] = p as u8;
        }
        r
    };
    let (ci, ei, si) = (inv(&C_POS), inv(&E_POS), inv(&S_POS));
    let mut s = St::ID;
    for p in 0..8 {
        s.c[p] = ci[c.cp[C_POS[p] as usize] as usize];
        s.e[p] = ei[c.ep[E_POS[p] as usize] as usize];
    }
    for p in 0..4 {
        s.s[p] = si[(c.ep[8 + S_POS[p] as usize] - 8) as usize];
    }
    s
}

/// A DR-move word that makes `st` from solved (not a shortest one): an optimal leave-slice finish of `st` (drvar's
/// lsida.rs), then a finish of the E slice that is left, by a search on all three coordinates; the word is the
/// inverse of the two.  Checked against `st` before it is returned.
pub fn dr_word(md: &Model, st: &St) -> Vec<usize> {
    let lsi = md.lsi.as_ref().expect("the model has the leave-slice search (leave_slice_search)");
    let mut fin = lsi.solution(&md.core, st);
    let left = fin.iter().fold(*st, |t, &m| t.apply_move(m));
    fin.extend(slice_finish(md, lsi, &left));
    let word: Vec<usize> = fin.iter().rev().map(|&m| MOVE_INV[m]).collect();
    assert_eq!(word.iter().fold(St::ID, |t, &m| t.apply_move(m)), *st, "the DR word makes the state");
    word
}

/// Solve corners, U/D edges and the E slice of `s` (IDA*; the bound is the larger of the leave-slice heuristic and
/// the E slice's own distance).  Used on states whose corners and U/D edges are solved, which are near.
fn slice_finish(md: &Model, lsi: &Lsida, s: &St) -> Vec<usize> {
    let core = &md.core;
    let mut sd = [255u8; 24];
    sd[0] = 0;
    let mut q = vec![0usize];
    let mut head = 0;
    while head < q.len() {
        let x = q[head];
        head += 1;
        for m in 0..NMOVES {
            let y = core.smove[m][x] as usize;
            if sd[y] == 255 {
                sd[y] = sd[x] + 1;
                q.push(y);
            }
        }
    }
    let h = |c: usize, e: usize, sl: usize| lsi.h(c, e).max(sd[sl]);
    #[allow(clippy::too_many_arguments)]
    fn dfs(core: &drvar::core::Core, h: &dyn Fn(usize, usize, usize) -> u8, c: usize, e: usize, sl: usize, g: u8, bound: u8, prev: usize, path: &mut Vec<usize>) -> bool {
        if g + h(c, e, sl) > bound {
            return false;
        }
        if c == 0 && e == 0 && sl == 0 {
            return true;
        }
        for m in 0..NMOVES {
            if Lsida::allowed(prev, m) {
                path.push(m);
                if dfs(core, h, core.cmove[m][c] as usize, core.emove[m][e] as usize, core.smove[m][sl] as usize, g + 1, bound, MOVE_FACE[m], path) {
                    return true;
                }
                path.pop();
            }
        }
        false
    }
    let (c, e, sl) = (rank_perm(&s.c), rank_perm(&s.e), rank_perm(&s.s));
    let mut bound = h(c, e, sl);
    let mut path = Vec::new();
    while !dfs(core, &h, c, e, sl, 0, bound, 6, &mut path) {
        bound += 1;
    }
    path
}

/// A scramble ready for the solver.
#[derive(Debug, Clone)]
pub struct Prepared {
    /// the axis the scramble is a DR on (U/D, F/B or R/L)
    pub axis: &'static str,
    /// the scramble with its faces renamed so that the DR is on U/D (the scramble itself when it already is)
    pub scramble: String,
    /// DR moves that make the same state
    pub dr: Vec<usize>,
    pub st: St,
}

/// The scramble as the solver takes it, or why it cannot be read.
pub fn prepare(md: &Model, scramble: &str) -> Result<Prepared, String> {
    let turns = parse(scramble)?;
    if turns.is_empty() {
        return Err("no moves".into());
    }
    for (axis, to) in AXES {
        let renamed = rename(scramble, to);
        let c = apply(&ID, &parse(&renamed)?);
        if c.is_dr() {
            let st = to_st(&c);
            return Ok(Prepared { axis, scramble: renamed.split_whitespace().collect::<Vec<_>>().join(" "), dr: dr_word(md, &st), st });
        }
    }
    let c = apply(&ID, &turns);
    let (bc, be) = (c.co.iter().filter(|&&o| o != 0).count(), c.eo.iter().filter(|&&o| o != 0).count());
    let out = c.ep[8..].iter().filter(|&&e| e < 8).count();
    Err(format!(
        "not a DR on any axis (on U/D: {bc} misoriented corner{}, {be} misoriented edge{} and {out} E-slice edge{} out of the slice)",
        if bc == 1 { "" } else { "s" },
        if be == 1 { "" } else { "s" },
        if out == 1 { "" } else { "s" }
    ))
}

/// The Kociemba face turns of drtools move m.
pub fn turns_of(m: usize) -> Vec<(usize, usize)> {
    let name = MOVE_NAME[m];
    parse(name).unwrap()
}

#[cfg(test)]
mod tests {
    use super::*;

    fn rng(seed: &mut u64) -> u64 {
        *seed ^= *seed << 13;
        *seed ^= *seed >> 7;
        *seed ^= *seed << 17;
        *seed
    }

    #[test]
    fn basic_turns_have_order_four() {
        for (f, b) in BASIC.iter().enumerate() {
            assert_eq!((0..4).fold(ID, |s, _| s.then(b)), ID, "face {f}");
        }
        // the sexy move has order 6
        let sexy = parse("R U R' U'").unwrap();
        assert_eq!((0..6).fold(ID, |s, _| apply(&s, &sexy)), ID);
    }

    /// Search for the position maps: those under which every DR move of drtools and the same move of the cubie
    /// model agree.  Prints them; `maps_agree_with_drtools` checks the ones in the constants.
    #[test]
    #[ignore]
    fn find_maps() {
        use drvar::core::unrank_perm;
        let mut seed = 7u64;
        let words: Vec<Vec<usize>> = (0..40).map(|_| (0..30).map(|_| (rng(&mut seed) % 10) as usize).collect()).collect();
        let pairs: Vec<(St, Cubie)> = words
            .iter()
            .map(|w| (w.iter().fold(St::ID, |s, &m| s.apply_move(m)), w.iter().fold(ID, |c, &m| apply(&c, &turns_of(m)))))
            .collect();
        let inv8 = |p: &[u8; 8]| {
            let mut r = [0u8; 8];
            for (i, &k) in p.iter().enumerate() {
                r[k as usize] = i as u8;
            }
            r
        };
        for r in 0..40320 {
            let pos: [u8; 8] = unrank_perm(r);
            let pi = inv8(&pos);
            if pairs.iter().all(|(s, c)| (0..8).all(|p| s.c[p] == pi[c.cp[pos[p] as usize] as usize])) {
                println!("C_POS {pos:?}");
            }
            if pairs.iter().all(|(s, c)| (0..8).all(|p| s.e[p] == pi[c.ep[pos[p] as usize] as usize])) {
                println!("E_POS {pos:?}");
            }
        }
        for r in 0..24 {
            let pos: [u8; 4] = unrank_perm(r);
            let mut pi = [0u8; 4];
            for (i, &k) in pos.iter().enumerate() {
                pi[k as usize] = i as u8;
            }
            if pairs.iter().all(|(s, c)| (0..4).all(|p| s.s[p] == pi[(c.ep[8 + pos[p] as usize] - 8) as usize])) {
                println!("S_POS {pos:?}");
            }
        }
    }

    #[test]
    fn maps_agree_with_drtools() {
        let mut seed = 11u64;
        for _ in 0..500 {
            let w: Vec<usize> = (0..40).map(|_| (rng(&mut seed) % 10) as usize).collect();
            let st = w.iter().fold(St::ID, |s, &m| s.apply_move(m));
            let c = w.iter().fold(ID, |c, &m| apply(&c, &turns_of(m)));
            assert!(c.is_dr());
            assert_eq!(to_st(&c), st, "word {w:?}");
        }
    }

    /// Cycle structure with each cycle's total twist (corners) or flip (edges): unchanged by conjugating with a
    /// cube rotation; a reflection negates twists, and a renaming that is no symmetry at all breaks cycle types.
    fn signature(c: &Cubie) -> (Vec<(usize, u8)>, Vec<(usize, u8)>) {
        fn cycles(p: &[u8], o: &[u8], m: u8) -> Vec<(usize, u8)> {
            let mut seen = vec![false; p.len()];
            let mut out = Vec::new();
            for i in 0..p.len() {
                let (mut j, mut len, mut tw) = (i, 0, 0u8);
                while !seen[j] {
                    seen[j] = true;
                    tw = (tw + o[j]) % m;
                    j = p[j] as usize;
                    len += 1;
                }
                if len > 0 {
                    out.push((len, tw));
                }
            }
            out.sort();
            out
        }
        (cycles(&c.cp, &c.co, 3), cycles(&c.ep, &c.eo, 2))
    }

    #[test]
    fn renamings_are_rotations() {
        let mut seed = 5u64;
        let mut differ = 0;
        for _ in 0..300 {
            let w: String = (0..25)
                .map(|_| format!("{}{} ", &FACES[(rng(&mut seed) % 6) as usize..][..1], ["", "2", "'"][(rng(&mut seed) % 3) as usize]))
                .collect();
            let a = signature(&apply(&ID, &parse(&w).unwrap()));
            for (name, to) in AXES {
                assert_eq!(signature(&apply(&ID, &parse(&rename(&w, to)).unwrap())), a, "{name}: {w}");
            }
            // the test has teeth: swapping U and D alone (a reflection) changes some signatures
            differ += usize::from(signature(&apply(&ID, &parse(&rename(&w, "DRFULB")).unwrap())) != a);
        }
        assert!(differ > 100, "the signature check would not catch a reflection ({differ} of 300)");
    }
}
