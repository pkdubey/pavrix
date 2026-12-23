//! Human-in-the-loop permission gates for sensitive tool calls.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum PermissionDecision { Allow, PromptHuman, Deny }