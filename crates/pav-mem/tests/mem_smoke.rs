#[test]
fn forgetting_curve_decays() {
    let s1 = pav_mem::forgetting::retention_score(10.0, 1.0);
    let s2 = pav_mem::forgetting::retention_score(10.0, 10.0);
    assert!(s1 > s2);
}