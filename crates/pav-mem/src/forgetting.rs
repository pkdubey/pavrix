//! Ebbinghaus-inspired forgetting curve for noise decay.
pub fn retention_score(strength: f32, elapsed_days: f32) -> f32 {
    (-elapsed_days / strength.max(0.01)).exp()
}