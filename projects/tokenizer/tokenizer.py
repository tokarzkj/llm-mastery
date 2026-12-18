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
        ids = list(text.encode("utf-8"))

        while len(self.vocab) < vocab_size:
            counts: dict[tuple[int, int], int] = {}
            for i in range(len(ids) - 1):
                pair = (ids[i], ids[i + 1])
                counts[pair] = counts.get(pair, 0) + 1

            best = max(counts, key=lambda pair: counts[pair])
            if (counts[best] < 2):
                break

            next_id = len(self.vocab)
            self.merges[best] = next_id
            self.vocab[next_id] = self.vocab[best[0]] + self.vocab[best[1]]
            ids = self._merge(ids, best, next_id)

    def _merge(self, ids: list[int], pair: tuple[int, int], idx:int) -> list[int]:
        new_ids = []
        i = 0
        while i < len(ids):
            if i < len(ids) - 1 and ids[i] == pair[0] and ids[i + 1] == pair[1]:
                new_ids.append(idx)
                i += 2
            else:
                new_ids.append(ids[i])
                i += 1

        return new_ids

    def encode(self, text: str) -> list[int]:
        ids = list(text.encode("utf-8"))
        for m, idx in self.merges.items():
            ids = self._merge(ids, m, idx)

        return ids

    def decode(self, ids: list[int]) -> str:
        encoded_str = [self.vocab[i] for i in ids]
        return b"".join(encoded_str).decode("utf-8")
