//! Corpus-based BPE merge training for PavTok.

use crate::vocab::Vocab;

/// Trains a PavTok vocabulary from an in-memory slice of UTF-8 documents.
pub fn train_from_corpus(_docs: &[&str], target_vocab_size: usize) -> Vocab {
    Vocab {
        target_size: target_vocab_size,
    }
}
