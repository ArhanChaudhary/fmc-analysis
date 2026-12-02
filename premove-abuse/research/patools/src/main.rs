//! patools: the computations of the premove-abuse study.  See the study's README.md.
//!
//! The cube model (`cubie.rs`) is is-dr-xs-worth-it's and the shared pieces (`common.rs`: views, coset move tables,
//! the EO distance) are eo-to-dr's, both used as they are.  The EO-kept DR distance of the 1,082,565 EO-solved cosets
//! is eo-to-dr's `out/big/eo-fb_dr_eo0.u8` (the eo = 0 part of `eo-fb_dr.u8`, proved in Lean by that study).
//!
//!   patools pairs OUTDIR                    the exact pair lists (linear state, premoved state) of the canonical frame
//!   patools joint OUTDIR SPEC OUT           an exact joint histogram over those pairs (see exact.rs)
//!   patools scr SCRAMBLES FIRST COUNT OUT   real attempts: every linear EO of at most 5 turns, every premove

// Shared with eo-to-dr and is-dr-xs-worth-it and used as they are there: not reformatted or linted here.
#[allow(dead_code, clippy::pedantic, clippy::needless_range_loop)]
#[rustfmt::skip]
#[path = "../../../../eo-to-dr/research/eodrtools/src/common.rs"]
mod common;
#[allow(dead_code, clippy::pedantic, clippy::needless_range_loop, clippy::unnecessary_map_or)]
#[rustfmt::skip]
#[path = "../../../../is-dr-xs-worth-it/research/xstools/src/cubie.rs"]
mod cubie;
mod exact;
mod scr;

/// eo-to-dr's EO-kept DR distance for the F/B EO, U/D DR cosets, index co * 495 + sl.
pub const EO0: &str = concat!(
    env!("CARGO_MANIFEST_DIR"),
    "/../../../eo-to-dr/research/out/big/eo-fb_dr_eo0.u8"
);

fn main() {
    let a: Vec<String> = std::env::args().collect();
    match a.get(1).map(String::as_str) {
        Some("pairs") => exact::pairs(&a[2]),
        Some("joint") => exact::joint(&a[2], &a[3], &a[4]),
        Some("scr") => scr::run(&a[2], a[3].parse().unwrap(), a[4].parse().unwrap(), &a[5]),
        _ => eprintln!("usage: patools pairs OUTDIR | joint OUTDIR SPEC OUT | scr FILE FIRST COUNT OUT"),
    }
}
