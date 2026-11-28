//! The library behind `drvar` (main.rs: the commands): the DR model, the searches and the skeleton/variant meta's
//! readings, without the commands' file paths, so that it also builds for wasm32 (skeleton-variant-meta/app).

/// Print and stop the process, or panic on wasm, where the caller (skeleton-variant-meta/app) reports the message.
#[cfg(not(target_family = "wasm"))]
#[macro_export]
macro_rules! fatal {
    ($($arg:tt)*) => {{
        eprintln!($($arg)*);
        std::process::exit(1)
    }};
}
#[cfg(target_family = "wasm")]
#[macro_export]
macro_rules! fatal {
    ($($arg:tt)*) => {{
        panic!($($arg)*)
    }};
}

#[allow(dead_code)]
#[path = "../../../../judging-a-dr/research/drtools/src/class.rs"]
pub mod class;
#[allow(dead_code)]
#[path = "../../../../judging-a-dr/research/drtools/src/core.rs"]
pub mod core;
#[allow(dead_code)]
#[path = "../../../../judging-a-dr/research/drtools/src/quot.rs"]
pub mod quot;
#[allow(dead_code)]
#[path = "../../../../judging-a-dr/research/drtools/src/reduced.rs"]
pub mod reduced;
pub mod model;
pub mod split;
pub mod search;
pub mod crisp;
pub mod crisp3;
pub mod meta;
pub mod tuple;
pub mod stdcmp;
pub mod stdord;
pub mod annot;
pub mod lsida;

use crate::core::{perm_parity, St};
use model::*;

pub struct Rng(pub u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 = self.0.wrapping_add(0x9E37_79B9_7F4A_7C15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
        z ^ (z >> 31)
    }
    pub fn below(&mut self, n: u64) -> u64 { self.next() % n }
}

/// A uniformly random DR state.
pub fn random_dr(md: &Model, rng: &mut Rng) -> St {
    loop {
        let c = rng.below(40320) as usize;
        let e = rng.below(40320) as usize;
        let s = rng.below(24) as usize;
        let st = St::unrank(c, e, s);
        if perm_parity(&st.c) ^ perm_parity(&st.e) == perm_parity(&st.s) && md.hg.get(&st).is_none() {
            return st;
        }
    }
}

/// The DR moves that produce state x from solved (the inverse of an optimal finish).
pub fn scramble_of(md: &Model, x: &St) -> Vec<usize> {
    let mut s = *x;
    let mut sol = Vec::new();
    let mut lf = 6;
    while md.opt(&s) > 0 {
        let d = md.opt(&s);
        let mv = (0..10).find(|&mv| allowed(lf, mv) && md.opt(&s.apply_move(mv)) + 1 == d).expect("table descent");
        sol.push(mv);
        s = s.apply_move(mv);
        lf = FACE[mv];
    }
    sol.iter().rev().map(|&m| [2, 1, 0, 5, 4, 3, 6, 7, 8, 9][m]).collect()
}
