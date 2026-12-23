//! FFI bridge to `pav-kernels-sys`.
pub fn backend_id() -> &'static str { pav_kernels_sys::active_backend() }