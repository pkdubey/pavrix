"""From-scratch contrastive vision-language aligner."""


class ContrastiveAligner:
    def similarity(self, img_vec: list[float], txt_vec: list[float]) -> float:
        return sum(a * b for a, b in zip(img_vec, txt_vec))
