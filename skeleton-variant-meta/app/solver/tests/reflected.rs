//! The app's solver counts reflected slices in the bound (drvar's tests/reflected.rs has the reading itself): the
//! lean output, which is what the page hands to annotate.py, names the reflected slice of the doc's 4b2 example
//! ("RV (good/reflected) and FH (good) ... a +0+4(+2) penalty") and has its +2.
use svm_solver::annotate_str;

#[test]
fn lean_output_has_the_reflected_slice_and_its_two_moves() {
    // the DR of the doc's 9-move solution B2 U2 R2 L2 U' F2 U' R2 U2, and its variant F2 U L2 F2 R2 F2 R2 U'
    let out = annotate_str("U2 R2 U F2 U L2 R2 U2 B2", None, 1, 99, None, true);
    assert!(out.lines().next().unwrap().contains(",\"refl\":true,\"rules\":\""), "the compiled-in rules count reflected slices");
    let line = out
        .lines()
        .find(|l| l.contains("\"t\":\"cls\"") && l.contains("\"side\":\"N\"") && l.contains("\"h\":\"F2 U L2 F2 R2 F2 R2 U'\""))
        .expect("the doc's variant is one of the DR's HTRs");
    let head = &line[..line.len().min(900)];
    assert!(line.contains("\"hkind\":\"R-V\"") && line.contains("\"hfe\":\"H\"") && line.contains("\"hre\":\"V\""), "{head}");
    assert!(line.contains("\"hbf\":false,\"hbr\":false,\"hrf\":false,\"hrr\":true"), "good slices, R reflected: {head}");
    // columns: simple, corner-case-aware, comprehensive, the cell's own shortest finish
    assert!(line.contains("\"nb\":[0,2,2,2]"), "{head}");
    // its shortest members are read the same way
    assert!(line.contains("\"rf\":false,\"rr\":true") && line.contains("\"n\":[0,2,2,2]"), "{head}");
}

/// The compiled-in rules are the doc's table of 9 Dec 2026: "RD, 1 bad slice, fr=1: +4" (+5 before, which was a
/// move over the shortest finish when cs=1).
#[test]
fn one_bad_slice_rd_with_odd_fr_is_plus_four() {
    let out = annotate_str("U2 R2 U F2 U L2 R2 U2 B2", None, 1, 99, None, true);
    let line = out
        .lines()
        .find(|l| l.contains("\"t\":\"cls\"") && l.contains("\"side\":\"N\"") && l.contains("\"h\":\"R2 D B2 U B2 U B2 L2 U'\""))
        .expect("an HTR of the DR with RD corners and one bad slice");
    let head = &line[..line.len().min(900)];
    assert!(line.contains("\"hkind\":\"R-D\"") && line.contains("\"hfe\":\"D\"") && line.contains("\"hre\":\"V\""), "{head}");
    assert!(line.contains("\"hbf\":false,\"hbr\":true") && line.contains("\"hfr\":1"), "the R slice is bad, fr=1: {head}");
    assert!(line.contains("\"nb\":[3,4,5,7]") && line.contains("\"n\":[3,4,5,7]"), "{head}");
}
