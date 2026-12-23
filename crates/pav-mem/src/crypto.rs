//! AES-256 at-rest encryption interface for persisted memories.
pub fn encryption_algorithm() -> &'static str { "AES-256-GCM" }