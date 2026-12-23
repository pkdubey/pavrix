"""CTC loss module for ASR."""


class CTCLoss:
    def compute(self, log_probs_len: int, target_len: int) -> float:
        return max(0.0, float(log_probs_len - target_len) * 0.1)
