//! The exact pair lists of the canonical frame, and joint histograms over them.
//!
//! Canonical frame: EO on F/B, DR on U/D, so the premove that matters is an R/L quarter turn.  A NISS EO with the
//! inverse-side turn (P) puts P^-1 in front of the scramble: the premoved state is `Q.then(V)` with Q = P^-1 and V the
//! state after scramble + EO.  For V uniform over the F/B-EO-solved states:
//!
//! * corners: slot i of the premoved state holds the piece V.cp[i] with twist `V.ct[i] + Q.ct[V.cp[i]]`, so the
//!   U/D twists change by delta[k] = Q.ct[k] for the piece k at each slot (non-zero exactly on the four pieces of the
//!   turned face).  A (linear, premoved) corner pair is (twists, twists + delta placed by where those pieces are).
//! * edges: the premoved state's E-slice mask marks the slots holding pieces k with `e_piece[Q.ep[k]]`.  So the
//!   pieces fall in four classes: E-slice before and after (2), before only (2), after only (2), neither (6), and a
//!   (linear, premoved) slice pair is a placement of those classes on the 12 slots.
//!
//! Every corner state (8! * 2187) is the same number of times each of the 918,540 corner pairs, and every edge state
//! with F/B EO solved (12!) is the same number of times each of the 83,160 slice pairs (checked below by brute force
//! on the model's own `then`).  Corner and edge permutation parity must agree in a real state; that changes nothing,
//! because swapping two edges of the "neither" class keeps the slice pair and flips the parity.  So the pair
//! (linear coset, premoved coset) of a uniformly random EO-solved state is uniform over the 918,540 x 83,160
//! combinations of a corner pair and a slice pair: an exact distribution.

use crate::common::{inv_move, parse, text, Ctx, Rng, NCO, NSL};
use crate::cubie::{Cubie, SOLVED};
use rayon::prelude::*;
use std::collections::HashMap;
use std::fs;
use std::io::Write;

/// The four premoves of the canonical frame as written on the inverse side: (R), (R'), (L), (L').
pub const PREMOVES: [&str; 4] = ["R", "R'", "L", "L'"];

fn decode_co(co: usize) -> [u8; 8] {
    let mut t = [0u8; 8];
    let mut v = co;
    let mut s = 0u8;
    for x in t.iter_mut().take(7) {
        *x = u8::try_from(v % 3).unwrap();
        v /= 3;
        s += *x;
    }
    t[7] = (3 - s % 3) % 3;
    t
}

fn encode_co(t: [u8; 8]) -> usize {
    let mut co = 0usize;
    for i in (0..7).rev() {
        co = co * 3 + t[i] as usize;
    }
    co
}

fn all_perms8() -> Vec<[u8; 8]> {
    let mut out = Vec::with_capacity(40320);
    let mut p = [0u8, 1, 2, 3, 4, 5, 6, 7];
    // Heap's algorithm
    let mut c = [0usize; 8];
    out.push(p);
    let mut i = 0;
    while i < 8 {
        if c[i] < i {
            if i % 2 == 0 {
                p.swap(0, i);
            } else {
                p.swap(c[i], i);
            }
            out.push(p);
            c[i] += 1;
            i = 0;
        } else {
            c[i] = 0;
            i += 1;
        }
    }
    out
}

/// Corner pairs (linear co, premoved co) for the premove Q = P^-1, each corner state counted once per pair.
fn corner_pairs(ctx: &Ctx, q: &Cubie) -> Vec<(u16, u16)> {
    let delta = q.ct;
    assert_eq!(
        delta.iter().filter(|&&d| d != 0).count(),
        4,
        "a quarter turn twists four corners"
    );
    let mut placements: HashMap<[u8; 8], u32> = HashMap::new();
    for cp in all_perms8() {
        let mut d = [0u8; 8];
        for i in 0..8 {
            d[i] = delta[cp[i] as usize];
        }
        *placements.entry(d).or_insert(0) += 1;
    }
    assert_eq!(placements.len(), 420);
    assert!(placements.values().all(|&n| n == 96));
    let mut ds: Vec<[u8; 8]> = placements.into_keys().collect();
    ds.sort_unstable();
    // check the formula against the model's own composition on random corner states
    let mut rng = Rng::new(17, 0);
    for _ in 0..200_000 {
        let x = crate::common::random_cube(&mut rng, true);
        let pre = q.then(&x);
        let mut t = [0u8; 8];
        for i in 0..8 {
            t[i] = (x.ct[i] + delta[x.cp[i] as usize]) % 3;
        }
        assert_eq!(ctx.coords(&pre).0, encode_co(t));
    }
    let mut out = Vec::with_capacity(NCO * ds.len());
    for col in 0..NCO {
        let t = decode_co(col);
        for d in &ds {
            let mut u = [0u8; 8];
            for i in 0..8 {
                u[i] = (t[i] + d[i]) % 3;
            }
            out.push((u16::try_from(col).unwrap(), u16::try_from(encode_co(u)).unwrap()));
        }
    }
    out
}

/// Every way to fill the 12 edge slots with `left[c]` edges of each class `c`, in order; `f` sees each filling.
fn rec(i: usize, left: &mut [usize; 4], slots: &mut [u8; 12], f: &mut dyn FnMut(&[u8; 12])) {
    if i == 12 {
        f(slots);
        return;
    }
    for c in 0..4 {
        if left[c] > 0 {
            left[c] -= 1;
            slots[i] = u8::try_from(c).unwrap();
            rec(i + 1, left, slots, f);
            left[c] += 1;
        }
    }
}

/// Slice pairs (linear sl, premoved sl) for the premove Q, one per placement of the four classes.
fn edge_pairs(ctx: &Ctx, q: &Cubie) -> Vec<(u16, u16)> {
    let e = &ctx.m.e_piece;
    // class of piece k: 0 E-slice before and after, 1 before only, 2 after only, 3 neither
    let cls: Vec<u8> = (0..12)
        .map(|k| match (e[k], e[q.ep[k] as usize]) {
            (true, true) => 0,
            (true, false) => 1,
            (false, true) => 2,
            (false, false) => 3,
        })
        .collect();
    let mut sizes = [0usize; 4];
    for &c in &cls {
        sizes[c as usize] += 1;
    }
    assert_eq!(
        sizes,
        [2, 2, 2, 6],
        "a quarter turn of R or L moves two E-slice edges out and two in"
    );
    assert!(q.ef.iter().all(|&f| f == 0), "an R/L turn keeps F/B EO");
    let mut out = Vec::new();
    let mut slots = [0u8; 12];
    let mut left = sizes;
    rec(0, &mut left, &mut slots, &mut |s| {
        let (mut ml, mut mp) = (0usize, 0usize);
        for (i, &c) in s.iter().enumerate() {
            if c <= 1 {
                ml |= 1 << i;
            }
            if c == 0 || c == 2 {
                mp |= 1 << i;
            }
        }
        out.push((ctx.m.comb[ml], ctx.m.comb[mp]));
    });
    assert_eq!(out.len(), 83_160);
    // check against the model's composition on random edge states
    let mut rng = Rng::new(18, 0);
    for _ in 0..200_000 {
        let x = crate::common::random_cube(&mut rng, true);
        let pre = q.then(&x);
        let (_, eo, slp) = ctx.coords(&pre);
        assert_eq!(eo, 0);
        let mut mp = 0usize;
        for i in 0..12 {
            let c = cls[x.ep[i] as usize];
            if c == 0 || c == 2 {
                mp |= 1 << i;
            }
        }
        assert_eq!(slp, ctx.m.comb[mp] as usize);
    }
    out
}

fn write_pairs(path: &str, v: &[(u16, u16)]) {
    let mut b = Vec::with_capacity(4 * v.len());
    for &(a, c) in v {
        b.extend_from_slice(&a.to_le_bytes());
        b.extend_from_slice(&c.to_le_bytes());
    }
    fs::write(path, b).unwrap();
}

fn read_pairs(path: &str) -> Vec<(u16, u16)> {
    let b = fs::read(path).unwrap_or_else(|_| panic!("missing {path}"));
    b.as_chunks::<4>()
        .0
        .iter()
        .map(|c| (u16::from_le_bytes([c[0], c[1]]), u16::from_le_bytes([c[2], c[3]])))
        .collect()
}

/// `patools pairs OUTDIR`: cpairs_<k>.bin and epairs_<k>.bin for the four premoves k = 0..3 ((R), (R'), (L), (L')).
pub fn pairs(outdir: &str) {
    let ctx = Ctx::new();
    for (k, p) in PREMOVES.iter().enumerate() {
        let pm = parse(p)[0];
        let q = ctx.mvc[inv_move(pm)];
        assert_eq!(q, ctx.m.apply(&SOLVED, &[inv_move(pm)]));
        let cp = corner_pairs(&ctx, &q);
        let ep = edge_pairs(&ctx, &q);
        write_pairs(&format!("{outdir}/cpairs_{k}.bin"), &cp);
        write_pairs(&format!("{outdir}/epairs_{k}.bin"), &ep);
        println!(
            "premove ({p}) = {} in front of the scramble: {} corner pairs, {} slice pairs",
            text(&[inv_move(pm)]),
            cp.len(),
            ep.len()
        );
    }
}

/// `patools joint OUTDIR SPEC OUT`.  SPEC is a text file of five lines:
///
/// ```text
/// premove K            (0..3: which pair lists)
/// fc PATH NA           a u8 per corner pair (values < NA), or "fc - 1"
/// fe PATH NB           a u8 per slice pair (values < NB), or "fe - 1"
/// lin PATH NC          a u8 per coset co * 495 + sl, read at the linear coset
/// pre PATH ND          a u8 per coset, read at the premoved coset
/// ```
///
/// OUT gets NA * NB * NC * ND little-endian u64 counts, row-major, summing to 918,540 * 83,160.
pub fn joint(outdir: &str, spec: &str, out: &str) {
    let spec = fs::read_to_string(spec).unwrap();
    let mut k = 0usize;
    let mut arr: HashMap<String, (Vec<u8>, usize)> = HashMap::new();
    for line in spec.lines().filter(|l| !l.trim().is_empty()) {
        let w: Vec<&str> = line.split_whitespace().collect();
        if w[0] == "premove" {
            k = w[1].parse().unwrap();
            continue;
        }
        let n: usize = w[2].parse().unwrap();
        let v = if w[1] == "-" {
            Vec::new()
        } else {
            fs::read(w[1]).unwrap_or_else(|_| panic!("missing {}", w[1]))
        };
        assert!(
            v.iter().all(|&x| (x as usize) < n),
            "{}: a value is not below {n}",
            w[1]
        );
        arr.insert(w[0].to_string(), (v, n));
    }
    let cp = read_pairs(&format!("{outdir}/cpairs_{k}.bin"));
    let ep = read_pairs(&format!("{outdir}/epairs_{k}.bin"));
    let (fc, na) = &arr["fc"];
    let (fe, nb) = &arr["fe"];
    let (lin, nc) = &arr["lin"];
    let (pre, nd) = &arr["pre"];
    let (na, nb, nc, nd) = (*na, *nb, *nc, *nd);
    assert!(fc.is_empty() || fc.len() == cp.len());
    assert!(fe.is_empty() || fe.len() == ep.len());
    assert_eq!(lin.len(), NCO * NSL);
    assert_eq!(pre.len(), NCO * NSL);
    // slice pairs grouped by the linear slice: (premoved slice, fe)
    let mut by_sl: Vec<Vec<(u16, u8)>> = vec![Vec::new(); NSL];
    for (i, &(sll, slp)) in ep.iter().enumerate() {
        by_sl[sll as usize].push((slp, if fe.is_empty() { 0 } else { fe[i] }));
    }
    let nbin = na * nb * nc * nd;
    let total = cp
        .par_iter()
        .enumerate()
        .fold(
            || vec![0u64; nbin],
            |mut h, (i, &(col, cop))| {
                let a = if fc.is_empty() { 0 } else { fc[i] as usize };
                let lrow = &lin[col as usize * NSL..(col as usize + 1) * NSL];
                let prow = &pre[cop as usize * NSL..(cop as usize + 1) * NSL];
                for (sll, grp) in by_sl.iter().enumerate() {
                    let c = lrow[sll] as usize;
                    let base = (a * nb) * nc;
                    for &(slp, b) in grp {
                        let d = prow[slp as usize] as usize;
                        h[((base + b as usize * nc) + c) * nd + d] += 1;
                    }
                }
                h
            },
        )
        .reduce(
            || vec![0u64; nbin],
            |mut a, b| {
                for (x, y) in a.iter_mut().zip(b) {
                    *x += y;
                }
                a
            },
        );
    assert_eq!(total.iter().sum::<u64>(), cp.len() as u64 * ep.len() as u64);
    let mut f = fs::File::create(out).unwrap();
    for v in total {
        f.write_all(&v.to_le_bytes()).unwrap();
    }
}
