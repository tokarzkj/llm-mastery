"""The Phase 1 contract — fill in these three methods.

Byte-pair encoding, from scratch, stdlib only.

    vocab_size = 256  ->  raw bytes, zero merges learned
    vocab_size > 256  ->  one new token per learned merge

encode/decode must be exact inverses for ANY string (see tests/).
"""
from __future__ import annotations


class BPETokenizer:
    def __init__(self) -> None:
        self.merges: dict[tuple[int, int], int] = {}
        self.vocab: dict[int, bytes] = {i: bytes([i]) for i in range(256)}

    def train(self, text: str, vocab_size: int) -> None:
        raise NotImplementedError

    def encode(self, text: str) -> list[int]:
        raise NotImplementedError

    def decode(self, ids: list[int]) -> str:
        raise NotImplementedError
