use pavtok::{indic::is_indic_char, PavTokenizer, Vocab};

#[test]
fn roundtrip_hindi_and_english() {
    let tok = PavTokenizer::new(Vocab::default());
    let sample = "Namaste भारत";
    let ids = tok.encode(sample);
    assert_eq!(tok.decode(&ids), sample);
    assert!(is_indic_char('भ'));
    assert!(!is_indic_char('A'));
}
