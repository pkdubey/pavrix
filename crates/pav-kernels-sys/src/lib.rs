//! FFI bindings to Pavrix C++/CUDA/ROCm/Metal kernels.

/// Returns the active kernel backend identifier.
pub fn active_backend() -> &'static str {
    "cpu-fallback"
}
