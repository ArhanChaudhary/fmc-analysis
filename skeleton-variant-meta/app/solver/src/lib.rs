//! The skeleton/variant meta's solver for the web app (../DESIGN.md): `drvar metaannot` as a WebAssembly module.
//!
//! The model is built from the two small files it needs, compiled in (cases216.tsv and the rules file annotate.py
//! uses: the doc's bounds of 9 Dec 2026 with the reflected slices, three lines per case); the exact table is left out (nothing
//! here reads it) and the leave-slice table is replaced by its search (drvar's lsida.rs).  So the output is the
//! CLI's, byte for byte; golden/ checks that on every example scramble.
//!
//! A plain C ABI, so that no binding generator is needed (golden/run_node.mjs is a complete caller):
//!
//!   alloc(len) -> ptr, dealloc(ptr, len)        memory for the input strings
//!   init()                                      build the model (about a second); once, before the rest
//!   annotate(ptr, len, m, pmax, cap, goal, lean)
//!                                               the lines of one DR given in DR moves (UTF-8 at ptr..ptr+len), as
//!                                               `drvar metaannot RULES SCRAMBLE M PMAX CAP GOAL [lean]` prints them;
//!                                               m or goal < 0: no override (the CLI's `-`); lean != 0: only what
//!                                               annotate.py reads (drvar's annot.rs `annotate`), which the app uses
//!   prepare(ptr, len)                           a pasted scramble (any face turns, UTF-8) read for the solver, as JSON:
//!                                               {"ok":true,"axis","rename","scramble","dr","subset","section","qt"}
//!                                               (cube.rs `prepare`; rename: the faces U R F D L B become, a cube.rs
//!                                               AXES entry; scramble: so renamed onto U/D when the DR is on another
//!                                               axis; dr: DR moves for the solver) or {"ok":false,"error"}
//!   result_ptr(), result_len()                  the output of the last call, or the panic message after a trap
//!
//! A failure (not DR moves, any `fatal!` or assertion) panics; wasm32 panics abort, so the call traps.  The panic
//! hook first leaves the message in the result buffer, and the caller reads it there.  The instance is not to be
//! used after a trap: the caller makes a new one.
pub mod cube;

use drvar::annot::Annotator;
use drvar::model::Model;
use std::sync::{Mutex, OnceLock};

const CASES: &str = include_str!("../../../../dr-variants/research/data/cases216.tsv");
const RULES: &str = include_str!("../../../../dr-variants/research/out/meta/rules_1209.tsv");
const RULES_NAME: &str = "rules_1209.tsv";

static MODEL: OnceLock<&'static Model> = OnceLock::new();
static ANNOTATOR: OnceLock<Annotator<'static>> = OnceLock::new();
static RESULT: Mutex<Vec<u8>> = Mutex::new(Vec::new());

fn set_result(bytes: Vec<u8>) {
    *RESULT.lock().unwrap_or_else(|e| e.into_inner()) = bytes;
}

/// The model, made once.  It lives for the whole instance, so it is leaked to `'static`.
pub fn model() -> &'static Model {
    MODEL.get_or_init(|| {
        let mut md = Model::from_text(CASES, Vec::new());
        md.leave_slice_search();
        Box::leak(Box::new(md))
    })
}

/// The annotator on the model, made once.
pub fn annotator() -> &'static Annotator<'static> {
    ANNOTATOR.get_or_init(|| Annotator::new(model(), RULES, RULES_NAME))
}

fn json_str(s: &str) -> String {
    let mut o = String::from("\"");
    for ch in s.chars() {
        match ch {
            '"' => o.push_str("\\\""),
            '\\' => o.push_str("\\\\"),
            c if (c as u32) < 0x20 => o.push_str(&format!("\\u{:04x}", c as u32)),
            c => o.push(c),
        }
    }
    o.push('"');
    o
}

/// A pasted scramble read for the solver, as the JSON the `prepare` export returns.
pub fn prepare_json(scramble: &str) -> String {
    let md = model();
    match cube::prepare(md, scramble) {
        Ok(p) => {
            let subset = md.subset(&p.st);
            let section = subset.split_whitespace().next().unwrap_or("").to_string();
            let rename = cube::AXES.iter().find(|(a, _)| *a == p.axis).map_or("URFDLB", |(_, to)| to);
            format!(
                "{{\"ok\":true,\"axis\":{},\"rename\":{},\"scramble\":{},\"dr\":{},\"subset\":{},\"section\":{},\"qt\":{}}}",
                json_str(p.axis),
                json_str(rename),
                json_str(&p.scramble),
                json_str(&drvar::model::wname(&p.dr)),
                json_str(&subset),
                json_str(&section),
                drvar::meta::qt_count(md, &p.st)
            )
        }
        Err(e) => format!("{{\"ok\":false,\"error\":{}}}", json_str(&e)),
    }
}

/// The lines of one DR given in DR moves (the safe core of the `annotate` export).
pub fn annotate_str(scr: &str, m: Option<usize>, pmax: u8, cap: u8, goal: Option<usize>, lean: bool) -> String {
    annotator().annotate(scr, m, goal, pmax, cap, lean)
}

#[no_mangle]
pub extern "C" fn alloc(len: usize) -> *mut u8 {
    let mut v = Vec::<u8>::with_capacity(len.max(1));
    let p = v.as_mut_ptr();
    std::mem::forget(v);
    p
}

/// # Safety
/// `ptr` and `len` as returned by and given to `alloc`.
#[no_mangle]
pub unsafe extern "C" fn dealloc(ptr: *mut u8, len: usize) {
    drop(Vec::from_raw_parts(ptr, 0, len.max(1)));
}

#[no_mangle]
pub extern "C" fn init() {
    std::panic::set_hook(Box::new(|info| set_result(format!("solver panic: {info}").into_bytes())));
    annotator();
}

/// # Safety
/// `ptr..ptr+len` readable, as written by the caller into memory from `alloc`.
#[no_mangle]
pub unsafe extern "C" fn annotate(ptr: *const u8, len: usize, m: i32, pmax: i32, cap: i32, goal: i32, lean: i32) {
    let scr = std::str::from_utf8(std::slice::from_raw_parts(ptr, len)).unwrap_or_else(|_| panic!("scramble is not UTF-8"));
    let opt = |v: i32| (v >= 0).then_some(v as usize);
    let out = annotate_str(scr, opt(m), pmax as u8, cap as u8, opt(goal), lean != 0);
    set_result(out.into_bytes());
}

/// # Safety
/// `ptr..ptr+len` readable, as written by the caller into memory from `alloc`.
#[no_mangle]
pub unsafe extern "C" fn prepare(ptr: *const u8, len: usize) {
    let txt = String::from_utf8_lossy(std::slice::from_raw_parts(ptr, len)).into_owned();
    set_result(prepare_json(&txt).into_bytes());
}

#[no_mangle]
pub extern "C" fn result_ptr() -> *const u8 {
    RESULT.lock().unwrap_or_else(|e| e.into_inner()).as_ptr()
}

#[no_mangle]
pub extern "C" fn result_len() -> usize {
    RESULT.lock().unwrap_or_else(|e| e.into_inner()).len()
}
