# Phase 1 — Build a BPE Tokenizer From Scratch

The exercise from README Phase 1: implement byte-pair encoding — the algorithm
that turns text into the token IDs every LLM consumes — with no dependencies.

## The contract

`tokenizer.py` must expose:

```python
class BPETokenizer:
    def train(self, text: str, vocab_size: int) -> None: ...
    def encode(self, text: str) -> list[int]: ...
    def decode(self, ids: list[int]) -> str: ...
```

- **train** learns merge rules from `text` until the vocabulary reaches
  `vocab_size` (256 = raw bytes, every merge adds one token).
- **encode** turns text into token IDs. Must be lossless for *any* string —
  emoji, CJK, accents — because your base vocabulary is bytes.
- **decode** turns IDs back into the exact original string.

## Getting data

```bash
./data/get_data.sh        # downloads two Project Gutenberg books
python3 tests/test_tokenizer.py
```

## The loop

1. `data/get_data.sh` → corpus
2. Implement `train` (find the most frequent adjacent pair, merge, repeat)
3. Implement `encode` / `decode`
4. `python3 tests/test_tokenizer.py` → all green
5. Re-read Karpathy's *"Let's build the GPT Tokenizer"* and compare choices
   with yours — where did he split on regex first? why?

## Verification

`tests/test_tokenizer.py` is the bar:

| Test | Proves |
|---|---|
| round-trip ASCII | encode/decode are inverses |
| round-trip unicode | byte-level fallback is correct |
| empty string | edge case handled |
| determinism | no hidden state surprises |
| compression | training actually learned something useful |

The tiktoken comparison prints compression ratios side by side — not an
assert, just an honest mirror.

## Stretch goals (after tests pass)

- Save/load the merge table (`tokenizer.json`)
- GPT-2-style pre-tokenization regex (split on word boundaries before merging)
- Plot: tokens-per-word vs vocab_size — find the diminishing-returns knee
- Encode `LOG.md` and `README.md`; which compresses better and why?
