//! A pasted scramble read for the solver, natively: what the web app's `prepare` export gives (lib.rs
//! `prepare_json`), for annotate.py's scramble inputs.
//!
//!   prepare "SCRAMBLE" ...          one JSON line per scramble
//!   prepare < FILE                  one JSON line per non-empty line of FILE
fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let lines: Vec<String> = if args.is_empty() {
        std::io::stdin().lines().map_while(Result::ok).filter(|l| !l.trim().is_empty()).collect()
    } else {
        args
    };
    for l in lines {
        println!("{}", svm_solver::prepare_json(l.trim()));
    }
}
