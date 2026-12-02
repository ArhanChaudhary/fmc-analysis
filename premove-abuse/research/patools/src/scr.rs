//! `patools scr SCRAMBLES FIRST COUNT OUT`: real attempts.  For each scramble S (lines FIRST .. FIRST + COUNT of the
//! file):
//!
//! * every linear EO E of at most 5 turns on each axis B (canonical, EO reached for the first time at its end, as in
//!   eo-to-dr), and for it, for each of the two other axes C: the coset (co * 495 + sl, in the view that carries C to
//!   U/D and B to F/B) of S E, and of P^-1 S E for the four quarter turns P of the third axis A.  P^-1 S E is the state
//!   a solver has when they do E on normal after switching (P), the inverse-side turn of a NISS EO on A.
//!   -> OUT.rows, 52 bytes a row: u32 scramble, u8 B, u8 |E|, 5 x u8 turns of E (255 = none), u8 0,
//!   2 x u32 linear coset (C in increasing order of the two axes other than B),
//!   2 x 4 x u32 premoved coset (for that C: the quarter turns of A, first face clockwise, counter-clockwise, then
//!   the second face).
//! * for each of the 12 quarter turns P: the fewest turns N with (P) N an EO on P's axis (N may be empty), the number
//!   of such N of each length 0..4 (canonical, first reach), and the best EO-kept DR after (P) N with |N| <= 4, on
//!   either DR axis, counted 1 + |N| + DR; also the bad edges on P's axis after the premove, and the bad edges of S on
//!   each axis -> OUT.tsv.
//!
//! Axes 0 R/L, 1 U/D, 2 F/B; faces U D R L F B; a turn is 3 * face + (quarter turns - 1).

use crate::common::{canon_ok, inv_move, parse, Ctx, FACE_AXIS, NONE};
use crate::cubie::{Cubie, SOLVED};
use rayon::prelude::*;
use std::fmt::Write as _;
use std::fs;
use std::io::Write;

const K: usize = 5;
const KN: usize = 4;

/// The four quarter turns of axis a: first face clockwise, counter-clockwise, second face the same.
pub fn quarters(a: usize) -> [usize; 4] {
    let f: Vec<usize> = (0..6).filter(|&f| FACE_AXIS[f] == a).collect();
    [3 * f[0], 3 * f[0] + 2, 3 * f[1], 3 * f[1] + 2]
}

struct Run<'a> {
    c: &'a Ctx,
    d: &'a [u8],
}

impl Run<'_> {
    fn eo_of(&self, s: &Cubie, y: usize) -> usize {
        Ctx::eo(&self.c.view(s, self.c.rot_eo[y]))
    }

    /// Canonical sequences from `s` that reach EO on y for the first time at their end, at most `left` turns.
    #[allow(clippy::many_single_char_names)] // s, y, e, p, n as in the module docs
    fn eos(
        &self,
        s: &Cubie,
        y: usize,
        left: usize,
        last: usize,
        path: &mut Vec<usize>,
        f: &mut dyn FnMut(&[usize], &Cubie),
    ) {
        let e = self.eo_of(s, y);
        if e == 0 {
            f(path, s);
            return;
        }
        if self.c.eodist[e] as usize > left {
            return;
        }
        for mv in 0..18 {
            if !canon_ok(last, mv) {
                continue;
            }
            let t = self.c.m.turn(s, mv);
            path.push(mv);
            self.eos(&t, y, left - 1, mv, path, f);
            path.pop();
        }
    }

    fn coset(&self, s: &Cubie, c: usize, b: usize) -> u32 {
        let (co, eo, sl) = self.c.coords(&self.c.view(s, self.c.rot_pair[c][b]));
        assert_eq!(eo, 0);
        u32::try_from(co * 495 + sl).unwrap()
    }

    fn one(&self, i: u32, s: &Cubie) -> (Vec<u8>, String) {
        let mut rows = Vec::new();
        for b in 0..3 {
            let cs: Vec<usize> = (0..3).filter(|&c| c != b).collect();
            let mut f = |path: &[usize], x: &Cubie| {
                rows.extend_from_slice(&i.to_le_bytes());
                rows.push(u8::try_from(b).unwrap());
                rows.push(u8::try_from(path.len()).unwrap());
                for j in 0..5 {
                    rows.push(path.get(j).map_or(255, |&m| u8::try_from(m).unwrap()));
                }
                rows.push(0);
                for &c in &cs {
                    rows.extend_from_slice(&self.coset(x, c, b).to_le_bytes());
                }
                for &c in &cs {
                    let a = 3 - b - c;
                    for p in quarters(a) {
                        let pre = self.c.mvc[inv_move(p)].then(x);
                        rows.extend_from_slice(&self.coset(&pre, c, b).to_le_bytes());
                    }
                }
            };
            self.eos(s, b, K, NONE, &mut Vec::new(), &mut f);
        }
        let mut line = format!("{i}");
        for y in 0..3 {
            write!(line, "\t{}", self.c.eodist[self.eo_of(s, y)]).unwrap();
        }
        let si = s.inverse();
        for y in 0..3 {
            write!(line, "\t{}", self.c.eodist[self.eo_of(&si, y)]).unwrap();
        }
        for y in 0..3 {
            write!(line, "\t{}", self.c.bad_edges(s, y)).unwrap();
        }
        for p in (0..18).filter(|m| m % 3 != 1) {
            let a = FACE_AXIS[p / 3];
            let st = self.c.mvc[inv_move(p)].then(s);
            let nd = self.c.eodist[self.eo_of(&st, a)];
            let mut cnt = [0u32; KN + 1];
            let mut best = 99usize;
            let mut f = |path: &[usize], x: &Cubie| {
                cnt[path.len()] += 1;
                for c in (0..3).filter(|&c| c != a) {
                    let co = self.coset(x, c, a) as usize;
                    best = best.min(1 + path.len() + self.d[co] as usize);
                }
            };
            self.eos(&st, a, KN, NONE, &mut Vec::new(), &mut f);
            write!(line, "\t{nd}\t{}", self.c.bad_edges(&st, a)).unwrap();
            for v in cnt {
                write!(line, "\t{v}").unwrap();
            }
            write!(line, "\t{best}").unwrap();
        }
        line.push('\n');
        (rows, line)
    }
}

pub fn run(file: &str, first: usize, count: usize, out: &str) {
    let ctx = Ctx::new();
    let d = fs::read(crate::EO0).expect("eo0 table");
    let r = Run { c: &ctx, d: &d };
    let text = fs::read_to_string(file).unwrap();
    let lines: Vec<&str> = text.lines().skip(first).take(count).collect();
    let res: Vec<(Vec<u8>, String)> = lines
        .par_iter()
        .enumerate()
        .map(|(j, l)| {
            let s = ctx.m.apply(&SOLVED, &parse(l));
            r.one(u32::try_from(first + j).unwrap(), &s)
        })
        .collect();
    let mut fr = fs::File::create(format!("{out}.rows")).unwrap();
    let mut head =
        String::from("i\teo_n_rl\teo_n_ud\teo_n_fb\teo_i_rl\teo_i_ud\teo_i_fb\tbad_rl\tbad_ud\tbad_fb");
    for p in (0..18).filter(|m| m % 3 != 1) {
        let nm = crate::common::NAMES[p];
        write!(head, "\t{nm}_d\t{nm}_bad").unwrap();
        for k in 0..=KN {
            write!(head, "\t{nm}_n{k}").unwrap();
        }
        write!(head, "\t{nm}_best").unwrap();
    }
    head.push('\n');
    let mut ft = fs::File::create(format!("{out}.tsv")).unwrap();
    ft.write_all(head.as_bytes()).unwrap();
    for (rows, line) in res {
        fr.write_all(&rows).unwrap();
        ft.write_all(line.as_bytes()).unwrap();
    }
}
