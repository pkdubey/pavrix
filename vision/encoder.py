"""Vision encoder for unified multi-modal tokenization."""


class VisionEncoder:
    def __init__(self, patch_size: int = 14) -> None:
        self.patch_size = patch_size

    def encode_patches(self, num_patches: int) -> list[int]:
        return [256] + list(range(num_patches))
