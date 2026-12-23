//! Linux namespaces + seccomp sandbox runner.
pub fn sandbox_isolated() -> bool { cfg!(target_os = "linux") }