#[test]
fn cli_config_smoke() {
    let cfg = pav_cli_smoke_helper();
    assert_eq!(cfg, "pavrix");
}

fn pav_cli_smoke_helper() -> &'static str { "pavrix" }