//! Shared types, error definitions, and configuration primitives for Pavrix.

/// Standard result type used across Pavrix Rust crates.
pub type Result<T> = std::result::Result<T, PavError>;

/// Core error enum for Pavrix runtime components.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum PavError {
    InvalidInput(String),
    NotImplemented(&'static str),
    SecurityViolation(String),
    Io(String),
}

impl std::fmt::Display for PavError {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        match self {
            Self::InvalidInput(msg) => write!(f, "invalid input: {msg}"),
            Self::NotImplemented(feat) => write!(f, "not yet implemented: {feat}"),
            Self::SecurityViolation(msg) => write!(f, "security violation: {msg}"),
            Self::Io(msg) => write!(f, "io error: {msg}"),
        }
    }
}

impl std::error::Error for PavError {}

/// Supported Pavrix model tiers.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ModelTier {
    PaV1,
    PaV7,
    PaV70,
}
