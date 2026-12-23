//! Vocabulary and modality marker definitions for PavTok.

/// Built-in modality and reasoning control markers.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum SpecialToken {
    Img,
    Audio,
    Vid,
    Tool,
    Think,
    Answer,
}

impl SpecialToken {
    pub fn as_str(&self) -> &'static str {
        match self {
            Self::Img => "<img>",
            Self::Audio => "<audio>",
            Self::Vid => "<vid>",
            Self::Tool => "<tool>",
            Self::Think => "<think>",
            Self::Answer => "<answer>",
        }
    }
}

/// Vocabulary metadata for PavTok (128K target size).
#[derive(Debug, Clone)]
pub struct Vocab {
    pub target_size: usize,
}

impl Default for Vocab {
    fn default() -> Self {
        Self { target_size: 128_000 }
    }
}
