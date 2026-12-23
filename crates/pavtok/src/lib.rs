//! PavTok — Zero-dependency byte-level BPE tokenizer with Indic script awareness.

pub mod bpe;
pub mod indic;
pub mod train;
pub mod vocab;

pub use bpe::PavTokenizer;
pub use vocab::{SpecialToken, Vocab};
