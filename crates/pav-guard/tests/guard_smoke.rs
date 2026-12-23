#[test]
fn telemetry_disabled_by_default() {
    assert!(pav_guard::constitution::ZERO_TELEMETRY);
}