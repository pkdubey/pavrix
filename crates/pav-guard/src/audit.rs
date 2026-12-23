//! Immutable local audit trail.
pub struct AuditEntry { pub action: String, pub timestamp_unix: u64 }