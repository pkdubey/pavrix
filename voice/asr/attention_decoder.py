"""Attention decoder for hybrid CTC/attention ASR."""


class AttentionDecoder:
    def decode_tokens(self, token_ids: list[int]) -> list[int]:
        return list(token_ids)
