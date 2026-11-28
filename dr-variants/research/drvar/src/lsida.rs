//! The optimal leave-slice DR finish by IDA*, in place of judging-a-dr's `ls_depth.u8` (112 MB) where that table is
//! not at hand (the web app, skeleton-variant-meta/app).  `Model::lsopt` uses it when the table is not loaded.
//!
//! The goal is the one `drtools lsbfs` writes: corner permutation and U/D-edge permutation solved, the E slice
//! anywhere, so the search runs on (corner coordinate, edge coordinate) and never looks at the slice.  The heuristic
//! is the larger of two exact distances: all corners with the positions of the U-layer edges, and all edges with the
//! positions of the U-layer corners (2 x 40320 x 70 bytes, built by BFS).
//!
//! Checked against `ls_depth.u8` on 100,985 states (every state of depth 18 among them) and on the 61 example
//! scrambles, with no mismatch; the spike that did it is skeleton-variant-meta/app/spike/lsida.
use crate::core::{rank_perm, unrank_perm, Core, St, MOVE_FACE, NMOVES};

const NSUB: usize = 70;

/// The positions (a 4-subset of 8, ranked 0..70) that hold pieces 0..3, for every coordinate, and its move table.
fn subset_coord(mv: &[[u16; 40320]]) -> (Vec<u8>, Vec<[u8; NSUB]>) {
    let mut rank = [255u8; 256];
    let mut k = 0u8;
    for (b, r) in rank.iter_mut().enumerate() {
        if b.count_ones() == 4 {
            *r = k;
            k += 1;
        }
    }
    let sub: Vec<u8> = (0..40320)
        .map(|x| {
            let p: [u8; 8] = unrank_perm(x);
            rank[(0..8).filter(|&i| p[i] < 4).fold(0usize, |b, i| b | 1 << i)]
        })
        .collect();
    let mut smv = vec![[255u8; NSUB]; NMOVES];
    for m in 0..NMOVES {
        for x in 0..40320 {
            let (s, t) = (sub[x] as usize, sub[mv[m][x] as usize]);
            assert!(smv[m][s] == 255 || smv[m][s] == t, "subset coordinate not well defined under moves");
            smv[m][s] = t;
        }
    }
    (sub, smv)
}

/// BFS on (full coordinate a, subset coordinate b) from (0, b0); index a * 70 + b.
fn bfs_pair(amv: &[[u16; 40320]], bmv: &[[u8; NSUB]], b0: u8) -> Vec<u8> {
    let mut d = vec![255u8; 40320 * NSUB];
    d[b0 as usize] = 0;
    let mut q = vec![b0 as u32];
    let mut head = 0;
    while head < q.len() {
        let i = q[head] as usize;
        head += 1;
        let (a, b) = (i / NSUB, i % NSUB);
        for m in 0..NMOVES {
            let j = amv[m][a] as usize * NSUB + bmv[m][b] as usize;
            if d[j] == 255 {
                d[j] = d[i] + 1;
                q.push(j as u32);
            }
        }
    }
    d
}

pub struct Lsida {
    /// corner * 70 + positions of the U-layer edges
    ce: Vec<u8>,
    /// edge * 70 + positions of the U-layer corners
    ec: Vec<u8>,
    esub: Vec<u8>,
    csub: Vec<u8>,
}

impl Lsida {
    pub fn new(core: &Core) -> Lsida {
        let (esub, esmv) = subset_coord(&core.emove);
        let (csub, csmv) = subset_coord(&core.cmove);
        let ce = bfs_pair(&core.cmove, &esmv, esub[0]);
        let ec = bfs_pair(&core.emove, &csmv, csub[0]);
        Lsida { ce, ec, esub, csub }
    }

    /// The heuristic: a lower bound on the leave-slice finish of (corner coordinate, edge coordinate).
    #[inline]
    pub fn h(&self, c: usize, e: usize) -> u8 {
        self.ce[c * NSUB + self.esub[e] as usize].max(self.ec[e * NSUB + self.csub[c] as usize])
    }

    /// Move `m` may follow a move of face `prev` (6: none): not the same face, and of two faces that commute (U/D,
    /// R/L, F/B) only the lower one first.
    #[inline]
    pub fn allowed(prev: usize, m: usize) -> bool {
        let f = MOVE_FACE[m];
        prev == 6 || (f != prev && !(f ^ 1 == prev && f < prev))
    }

    /// Depth-first within `bound`; on success `path` holds the moves.
    fn dfs(&self, core: &Core, c: usize, e: usize, g: u8, bound: u8, prev: usize, path: &mut Vec<usize>) -> bool {
        if g + self.h(c, e) > bound {
            return false;
        }
        if c == 0 && e == 0 {
            return true;
        }
        for m in 0..NMOVES {
            if Self::allowed(prev, m) {
                path.push(m);
                if self.dfs(core, core.cmove[m][c] as usize, core.emove[m][e] as usize, g + 1, bound, MOVE_FACE[m], path) {
                    return true;
                }
                path.pop();
            }
        }
        false
    }

    /// Optimal leave-slice DR finish of `s`.
    pub fn opt(&self, core: &Core, s: &St) -> u8 {
        self.solution(core, s).len() as u8
    }

    /// An optimal leave-slice DR finish of `s`: DR moves that solve its corners and U/D edges.
    pub fn solution(&self, core: &Core, s: &St) -> Vec<usize> {
        let (c, e) = (rank_perm(&s.c), rank_perm(&s.e));
        let mut bound = self.h(c, e);
        let mut path = Vec::new();
        while !self.dfs(core, c, e, 0, bound, 6, &mut path) {
            bound += 1;
        }
        path
    }
}
