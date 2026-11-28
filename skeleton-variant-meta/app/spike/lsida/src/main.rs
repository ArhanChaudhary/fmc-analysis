//! Spike for the web app (../../DESIGN.md, phase 0): the optimal leave-slice DR finish of a DR state by IDA*, in
//! place of judging-a-dr's 112 MB `ls_depth.u8`, which the web app cannot download for the 5 lookups a scramble
//! needs.
//!
//! The leave-slice goal is the one `drtools lsbfs` writes: corner permutation and U/D-edge permutation solved, the
//! E slice anywhere.  So the search runs on (corner coordinate, edge coordinate), 40320 x 40320 states, with
//! drtools' move tables, and never looks at the slice.
//!
//! usage: lsida check LS_DEPTH.u8 HEUR N SEED    N random states, every state of depth 18 and every 20th table entry
//!                                              of depth 17, against the table
//!        lsida time HEUR N SEED                 N random states, no table: time and nodes only
//!        lsida scr HEUR < LIST                  LIST: `ID<tab>DR MOVES` per line -> `ID lsopt lsopt_turn`, the
//!                                              two numbers of `drvar metaannot`'s "dr" line
//! HEUR: `simple` (max of the corner and the edge distance, 2 x 40320 bytes)
//!       `pair`   (max of: all corners with the positions of the U-layer edges, and all edges with the positions of
//!                the U-layer corners; 2 x 40320 x 70 bytes)
/// drtools' modules call the crate's `fatal!`.
macro_rules! fatal {
    ($($arg:tt)*) => {{
        eprintln!($($arg)*);
        std::process::exit(1)
    }};
}

#[allow(dead_code)]
#[path = "../../../../../judging-a-dr/research/drtools/src/core.rs"]
mod core;
// reduced.rs reads files with std::os::unix (FileExt::read_exact_at), so it does not build for wasm; only `check`
// needs it (CornerClasses, to index the table)
#[cfg(not(target_family = "wasm"))]
#[allow(dead_code)]
#[path = "../../../../../judging-a-dr/research/drtools/src/reduced.rs"]
mod reduced;

use crate::core::{Core, NC, NE, NMOVES, MOVE_FACE};
use std::time::Instant;

/// Distances in one coordinate under the 10 DR moves, from coordinate 0.
fn bfs(mv: &[[u16; 40320]]) -> Vec<u8> {
    let mut d = vec![255u8; mv[0].len()];
    d[0] = 0;
    let mut q = vec![0usize];
    let mut head = 0;
    while head < q.len() {
        let x = q[head];
        head += 1;
        for m in 0..NMOVES {
            let y = mv[m][x] as usize;
            if d[y] == 255 {
                d[y] = d[x] + 1;
                q.push(y);
            }
        }
    }
    d
}

trait Heur {
    fn h(&self, c: usize, e: usize) -> u8;
}

struct Simple {
    cd: Vec<u8>,
    ed: Vec<u8>,
}
impl Heur for Simple {
    #[inline]
    fn h(&self, c: usize, e: usize) -> u8 {
        self.cd[c].max(self.ed[e])
    }
}

/// Move `m` may follow a move of face `prev` (6: none): not the same face, and of two faces that commute (U/D, R/L,
/// F/B) only the lower one first.
#[inline]
fn allowed(prev: usize, m: usize) -> bool {
    let f = MOVE_FACE[m];
    prev == 6 || (f != prev && !(f ^ 1 == prev && f < prev))
}

/// The positions (a 4-subset of 8, ranked 0..70) that hold pieces 0..3, for every coordinate, and its move table,
/// read off the full move table (and checked to be well defined).
fn subset_coord(mv: &[[u16; 40320]], unrank: impl Fn(usize) -> [u8; 8]) -> (Vec<u8>, Vec<[u8; 70]>) {
    let mut rank = [255u8; 256];
    let mut k = 0u8;
    for b in 0..256usize {
        if b.count_ones() == 4 {
            rank[b] = k;
            k += 1;
        }
    }
    let sub: Vec<u8> = (0..40320)
        .map(|x| {
            let p = unrank(x);
            rank[(0..8).filter(|&i| p[i] < 4).fold(0usize, |b, i| b | 1 << i)]
        })
        .collect();
    let mut smv = vec![[255u8; 70]; NMOVES];
    for m in 0..NMOVES {
        for x in 0..40320 {
            let (s, t) = (sub[x] as usize, sub[mv[m][x] as usize]);
            assert!(smv[m][s] == 255 || smv[m][s] == t, "subset coordinate not well defined under moves");
            smv[m][s] = t;
        }
    }
    (sub, smv)
}

/// BFS on (full coordinate a, subset coordinate b) from (0, b0): index a * 70 + b.
fn bfs_pair(amv: &[[u16; 40320]], bmv: &[[u8; 70]], b0: u8) -> Vec<u8> {
    let mut d = vec![255u8; 40320 * 70];
    let start = b0 as usize;
    d[start] = 0;
    let mut q = vec![start as u32];
    let mut head = 0;
    while head < q.len() {
        let i = q[head] as usize;
        head += 1;
        let (a, b) = (i / 70, i % 70);
        for m in 0..NMOVES {
            let j = amv[m][a] as usize * 70 + bmv[m][b] as usize;
            if d[j] == 255 {
                d[j] = d[i] + 1;
                q.push(j as u32);
            }
        }
    }
    d
}

struct Pair {
    ce: Vec<u8>,  // corner * 70 + U-edge positions
    ec: Vec<u8>,  // edge * 70 + U-corner positions
    esub: Vec<u8>,
    csub: Vec<u8>,
}
impl Heur for Pair {
    #[inline]
    fn h(&self, c: usize, e: usize) -> u8 {
        self.ce[c * 70 + self.esub[e] as usize].max(self.ec[e * 70 + self.csub[c] as usize])
    }
}

impl Heur for Box<dyn Heur> {
    #[inline]
    fn h(&self, c: usize, e: usize) -> u8 {
        (**self).h(c, e)
    }
}

struct Search<'a, H: Heur> {
    core: &'a Core,
    h: &'a H,
    nodes: u64,
}
impl<'a, H: Heur> Search<'a, H> {
    fn dfs(&mut self, c: usize, e: usize, g: u8, bound: u8, prev: usize) -> bool {
        self.nodes += 1;
        let h = self.h.h(c, e);
        if g + h > bound {
            return false;
        }
        if c == 0 && e == 0 {
            return true;
        }
        for m in 0..NMOVES {
            if allowed(prev, m) {
                let (c2, e2) = (self.core.cmove[m][c] as usize, self.core.emove[m][e] as usize);
                if self.dfs(c2, e2, g + 1, bound, MOVE_FACE[m]) {
                    return true;
                }
            }
        }
        false
    }
    /// Optimal leave-slice length, and the nodes it took.
    fn solve(&mut self, c: usize, e: usize) -> (u8, u64) {
        self.nodes = 0;
        let mut bound = self.h.h(c, e);
        while !self.dfs(c, e, 0, bound, 6) {
            bound += 1;
        }
        (bound, self.nodes)
    }
}

struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        self.0
    }
}

fn heur(core: &Core, name: &str) -> Box<dyn Heur> {
    match name {
        "simple" => Box::new(Simple { cd: bfs(&core.cmove), ed: bfs(&core.emove) }),
        "pair" => {
            let (esub, esmv) = subset_coord(&core.emove, crate::core::unrank_perm::<8>);
            let (csub, csmv) = subset_coord(&core.cmove, crate::core::unrank_perm::<8>);
            let ce = bfs_pair(&core.cmove, &esmv, esub[0]);
            let ec = bfs_pair(&core.emove, &csmv, csub[0]);
            Box::new(Pair { ce, ec, esub, csub })
        }
        _ => panic!("unknown heuristic {name}"),
    }
}

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let t0 = Instant::now();
    let core = Core::new();
    if a[1] == "scr" {
        let h = heur(&core, &a[2]);
        let mut s = Search { core: &core, h: &h, nodes: 0 };
        let mut solve = |x: crate::core::St| s.solve(crate::core::rank_perm(&x.c), crate::core::rank_perm(&x.e)).0;
        for line in std::io::stdin().lines().map(|l| l.unwrap()).filter(|l| !l.trim().is_empty()) {
            let (id, mv) = line.split_once('\t').unwrap();
            let w = crate::core::parse_moves(mv.trim().as_bytes(), 64).expect("not DR moves");
            let x = w.iter().fold(crate::core::St::ID, |t, &m| t.apply_move(m));
            // annot.rs `turned`: (U D')^j
            let turned = |j: usize| (0..j).fold(x, |t, _| t.apply_move(0).apply_move(5));
            let (ls, lst) = (solve(x), (0..4).map(|j| solve(turned(j))).min().unwrap());
            println!("{id} {ls} {lst}");
        }
        return;
    }
    let check = a[1] == "check";
    let (hname, n, seed) = if check { (&a[3], &a[4], &a[5]) } else { (&a[2], &a[3], &a[4]) };
    let (n, seed): (usize, u64) = (n.parse().unwrap(), seed.parse().unwrap());
    let h = heur(&core, hname);
    eprintln!("tables built in {:.2}s", t0.elapsed().as_secs_f64());

    let mut states: Vec<(usize, usize)> = Vec::new();
    let mut rng = Rng(seed.max(1));
    for _ in 0..n {
        states.push(((rng.next() % NC as u64) as usize, (rng.next() % NE as u64) as usize));
    }
    // the table, and with it the deepest states, when checking
    #[cfg(target_family = "wasm")]
    let table: Option<(Vec<u8>, ())> = if check { panic!("check needs the table: not on wasm") } else { None };
    #[cfg(target_family = "wasm")]
    let lookup = |_c: usize, _e: usize| -> u8 { unreachable!() };
    #[cfg(not(target_family = "wasm"))]
    let table = if check {
        let ls = std::fs::read(&a[2]).unwrap();
        let cc = reduced::CornerClasses::new(&core);
        assert_eq!(ls.len(), cc.nclass * NE);
        for (i, &d) in ls.iter().enumerate() {
            if d == 18 || (d == 17 && i % 20 == 0) {
                states.push((cc.crep[i / NE], i % NE));
            }
        }
        Some((ls, cc))
    } else {
        None
    };
    #[cfg(not(target_family = "wasm"))]
    let lookup = |c: usize, e: usize| -> u8 {
        let (ls, cc) = table.as_ref().unwrap();
        ls[cc.cclass[c] as usize * NE + core.esym[cc.csymto[c] as usize][e] as usize]
    };

    let mut s = Search { core: &core, h: &h, nodes: 0 };
    let (mut bad, mut tmax, mut nmax, mut tsum, mut nsum) = (0, 0f64, 0u64, 0f64, 0u64);
    let mut by_depth = [(0usize, 0f64, 0f64); 19];
    for &(c, e) in &states {
        let t = Instant::now();
        let (d, nodes) = s.solve(c, e);
        let dt = t.elapsed().as_secs_f64();
        if check && lookup(c, e) != d {
            bad += 1;
            eprintln!("MISMATCH c={c} e={e}: search {d}, table {}", lookup(c, e));
        }
        tmax = tmax.max(dt);
        nmax = nmax.max(nodes);
        tsum += dt;
        nsum += nodes;
        let b = &mut by_depth[d as usize];
        b.0 += 1;
        b.1 += dt;
        b.2 = b.2.max(dt);
    }
    let k = states.len();
    println!("heuristic {hname}: {k} states ({n} random{}), mismatches {bad}", if check { " + every depth-18 state + every 20th depth-17 entry" } else { "" });
    println!("time mean {:.2} ms, max {:.1} ms; nodes mean {}, max {}", 1e3 * tsum / k as f64, 1e3 * tmax, nsum / k as u64, nmax);
    for (d, &(cnt, ts, tm)) in by_depth.iter().enumerate() {
        if cnt > 0 {
            println!("  depth {d:2}: {cnt:6} states, mean {:8.2} ms, max {:8.1} ms", 1e3 * ts / cnt as f64, 1e3 * tm);
        }
    }
}
