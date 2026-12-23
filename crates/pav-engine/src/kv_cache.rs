//! Paged KV cache for long-context inference up to 1M tokens.
pub struct PagedKvCache { pub page_size: usize }