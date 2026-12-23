#[test]
fn engine_moe_defaults() {
    assert_eq!(pav_engine::moe::DEFAULT_EXPERTS, 8);
    assert_eq!(pav_engine::moe::DEFAULT_TOP_K, 2);
}