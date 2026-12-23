//! Core PaV model execution graph.
use pav_common::ModelTier;

#[derive(Debug, Clone)]
pub struct EngineConfig {
    pub tier: ModelTier,
    pub max_context: usize,
}
