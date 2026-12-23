//! Indic script detection and Unicode normalization helpers (22 scheduled Indian languages).

/// Returns `true` if the character belongs to a major Indic Unicode block.
pub fn is_indic_char(ch: char) -> bool {
    let code = ch as u32;
    matches!(
        code,
        0x0900..=0x097F   // Devanagari
        | 0x0980..=0x09FF // Bengali
        | 0x0A00..=0x0A7F // Gurmukhi
        | 0x0A80..=0x0AFF // Gujarati
        | 0x0B00..=0x0B7F // Odia
        | 0x0B80..=0x0BFF // Tamil
        | 0x0C00..=0x0C7F // Telugu
        | 0x0C80..=0x0CFF // Kannada
        | 0x0D00..=0x0D7F // Malayalam
    )
}
