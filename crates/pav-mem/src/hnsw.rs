//! Custom HNSW vector index supporting INT8 quantization.
pub struct HnswIndex { pub dimensions: usize, pub max_elements: usize }