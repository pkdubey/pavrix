//! Custom INT4 / INT8 / FP8 quantization primitives.
#[derive(Debug, Clone, Copy)]
pub enum QuantFormat { Int4, Int8, Fp8 }