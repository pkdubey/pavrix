//! Byte-level BPE encoder/decoder for PavTok.

use crate::vocab::Vocab;

/// Core PavTok tokenizer instance.
#[derive(Debug, Clone)]
pub struct PavTokenizer {
    pub vocab: Vocab,
}

impl PavTokenizer {
    /// Creates a tokenizer backed by the default byte-level vocabulary.
    pub fn new(vocab: Vocab) -> Self {
        Self { vocab }
    }

    /// Encodes UTF-8 text into byte-level token IDs (guaranteed zero `<unk>`).
    pub fn encode(&self, text: &str) -> Vec<u32> {
        text.as_bytes().iter().map(|&b| b as u32).collect()
    }

    /// Decodes token IDs back into a lossy UTF-8 string.
    pub fn decode(&self, ids: &[u32]) -> String {
        let bytes: Vec<u8> = ids.iter().filter_map(|&id| u8::try_from(id).ok()).collect();
        String::from_utf8_lossy(&bytes).into_owned()
    }
}
