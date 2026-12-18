# Phase 1 — Build a BPE Tokenizer From Scratch

The exercise from README Phase 1: implement byte-pair encoding — the algorithm
that turns text into the token IDs every LLM consumes — with no dependencies.

## Why encode at all?

A neural network is a stack of matrix multiplications. It consumes vectors of
numbers and produces vectors of numbers — so before *anything* else can
happen, text must become numbers. Consistently and reversibly: the same string
must always map to the same IDs, everywhere, forever.

Three hard constraints shape the design:

1. **The model's output layer is a probability over a fixed vocabulary.**
   Every generation step is a `vocab_size`-way classification — one logit per
   possible token. This is why vocab size is an architectural choice baked
   into the model, not an implementation detail.
2. **Sequence length costs compute.** Attention scales O(n²) with sequence
   length. If every word became ~6 character-tokens, every document would be
   2–3× longer than necessary. Tokenizers exist to *compress* text into
   fewer, meaningful units.
3. **No unknowns allowed.** Real text has emojis, code, CJK, typos. A
   vocabulary of whole words would eventually meet a string it can't
   represent. Starting from all 256 bytes guarantees every string can be
   encoded and decoded losslessly.

Byte-pair encoding is the compromise that satisfies all three: begin with
256 raw bytes (solves 3), then *learn* merge rules that glue frequent
adjacent pairs into single new tokens (solves 2), stopping at a vocab size
that balances embedding-matrix cost against sequence length (tunes 1).

What your trained tokenizer should reveal:

- `" the"` → probably 1 token; `"tokenization"` → a few; a random UUID →
  many (roughly one token per byte — nothing repeats)
- Natural English compresses: production tokenizers (50k–128k vocab) reach
  ~3–4× fewer tokens than bytes. **Your vocab-512 build should land around
  ~1.5–2.5×** — the gap is vocabulary size, not a bug in your code
- Random bytes compress ~1× on any tokenizer (nothing repeats)
- Compression improves as `vocab_size` grows, with diminishing returns —
  that's the stretch-goal curve below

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
2. **Understand the algorithm** (~10 min): read ONLY Wikipedia's worked
   example (`aaabdaaabac` → merges). That *is* the algorithm — count adjacent
   pairs, merge the most frequent, repeat.
   **Skip HF course ch. 6.5 for now** — it presents BPE with pre-tokenization
   and word-frequency weighting, refinements our exercise deliberately omits
   (they return as stretch goals). Reading it before coding is how you end up
   looking for words in an algorithm that never sees them.
3. Skim **minbpe's `exercise.md`** — the build spec. Our scaffold is his
   Step 1; his Steps 2–3 are our stretch goals, upgraded
4. Implement `train` (find the most frequent adjacent pair, merge, repeat)
5. Implement `encode` / `decode`
6. `make all` (or `python3 tests/test_tokenizer.py`) → all green
7. **Explain what you wrote, mechanically** — fill in `notes/phase-1.md`
   from memory, *before* watching anything
8. *Now* watch Karpathy's *"Let's build the GPT Tokenizer"* and compare
   choices with yours — where did he split on regex first? why?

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

### Resources
- **Wikipedia — Byte pair encoding** (read first: the canonical worked example, `aaabdaaabac` → merges → encoding): https://en.wikipedia.org/wiki/Byte_pair_encoding
- **minbpe — `exercise.md`** (the build spec — what to implement): https://github.com/karpathy/minbpe/blob/master/exercise.md
- **Hugging Face LLM Course, ch. 6.5 — BPE tokenization** (OPTIONAL, after your tests pass: the full pipeline including pre-tokenization — see the loop note above): https://huggingface.co/learn/llm-course/chapter6/5
- **Karpathy — "Let's build the GPT Tokenizer"** (watch AFTER implementing): https://www.youtube.com/watch?v=zduSFxRajkE
- **minbpe** (Karpathy's reference implementation — compare, don't copy): https://github.com/karpathy/minbpe
- **Paper: Sennrich et al. — "Neural Machine Translation of Rare Words with Subword Units"** (the original BPE-for-NLP paper, arXiv 1508.07909): https://arxiv.org/abs/1508.07909
- **tiktoken** (OpenAI's tokenizer — the test suite compares compression against it): https://github.com/openai/tiktoken

## Stretch goals (after tests pass)

- Save/load the merge table (`tokenizer.json`)
- GPT-2-style pre-tokenization regex (split on word boundaries before merging)
- Plot: tokens-per-word vs vocab_size — find the diminishing-returns knee
- Encode `LOG.md` and `README.md`; which compresses better and why?
