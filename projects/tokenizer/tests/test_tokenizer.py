#!/usr/bin/env python3
"""Round-trip verification for the Phase 1 BPE tokenizer.

    python3 tests/test_tokenizer.py

All tests must pass before Phase 1 is complete. The tiktoken block at the
end is informational only (auto-skipped if tiktoken is not installed).
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tokenizer import BPETokenizer

DATA_DIR = ROOT / "data"
VOCAB_SIZE = 512

SYNTHETIC = (
    "the quick brown fox jumps over the lazy dog. " * 40
    + "to be or not to be, that is the question. " * 40
    + "tokenization compresses frequent sequences into single tokens. " * 20
)


def load_corpus() -> str:
    files = sorted(DATA_DIR.glob("*.txt"))
    if not files:
        print(f"[info] no corpus in data/ — using synthetic text (run data/get_data.sh for the real thing)\n")
        return SYNTHETIC
    text = ""
    for f in files[:2]:
        text += f.read_text(encoding="utf-8", errors="replace")
    return text[:200_000]


EXOTIC = (
    "Héllo wörld — naïve café résumé. "
    "日本語のテキスト。中文文本。한국어 텍스트. "
    "Emoji: 🚀🔥🤖 and mixed emoji 👨‍👩‍👧‍👦. "
    "Tabs\tand\nnewlines\r\nplus a literal NUL \x00 char ✓ ✗ ≈ £€¥"
)


def test_roundtrip_ascii(t: BPETokenizer, corpus: str) -> None:
    sample = corpus[:5_000]
    ids = t.encode(sample)
    assert isinstance(ids, list), "encode must return a list"
    assert all(isinstance(i, int) for i in ids), "encode must return a list of ints"
    assert t.decode(ids) == sample, "decode(encode(x)) != x on ASCII text"


def test_roundtrip_unicode(t: BPETokenizer, corpus: str) -> None:
    ids = t.encode(EXOTIC)
    assert t.decode(ids) == EXOTIC, "decode(encode(x)) != x on unicode/emoji/CJK"


def test_roundtrip_empty(t: BPETokenizer, corpus: str) -> None:
    assert t.encode("") == [], "encode('') should be an empty list"
    assert t.decode([]) == "", "decode([]) should be an empty string"


def test_deterministic(t: BPETokenizer, corpus: str) -> None:
    sample = corpus[:2_000]
    assert t.encode(sample) == t.encode(sample), "encode is not deterministic"


def test_compression(t: BPETokenizer, corpus: str) -> None:
    n_bytes = len(corpus.encode("utf-8"))
    n_tokens = len(t.encode(corpus))
    ratio = n_bytes / n_tokens if n_tokens else 0.0
    print(f"       compression: {n_bytes:,} bytes -> {n_tokens:,} tokens ({ratio:.2f}x)")
    assert n_tokens < n_bytes * 0.95, "trained tokenizer compresses worse than raw bytes — training is not learning merges"


TESTS = [test_roundtrip_ascii, test_roundtrip_unicode, test_roundtrip_empty,
         test_deterministic, test_compression]


def tiktoken_report(corpus: str, t: BPETokenizer) -> None:
    try:
        import tiktoken
    except ImportError:
        print("\n[tiktoken] not installed — skipping comparison (optional)")
        return
    try:
        enc = tiktoken.get_encoding("o200k_base")
        mine = len(corpus.encode("utf-8")) / max(len(t.encode(corpus)), 1)
    except NotImplementedError:
        print("\n[tiktoken] encode() not implemented yet — comparison skipped")
        return
    except Exception as e:
        print(f"\n[tiktoken] comparison skipped ({type(e).__name__}: {e})")
        return
    theirs = len(corpus.encode("utf-8")) / max(len(enc.encode(corpus)), 1)
    print(f"\n[tiktoken] compression on same corpus:  yours {mine:.2f}x  vs  o200k_base {theirs:.2f}x")


def main() -> int:
    corpus = load_corpus()
    print(f"[info] corpus: {len(corpus):,} chars\n")

    t = BPETokenizer()
    print(f"[info] training on {VOCAB_SIZE}-token vocab ...")
    try:
        t.train(corpus, VOCAB_SIZE)
    except NotImplementedError:
        print("\n[todo] tokenizer.py: train() is not implemented yet — start there.")
        print("       Contract and hints are in projects/tokenizer/README.md")
        return 1
    print("[info] trained\n")

    failed = 0
    for test in TESTS:
        name = test.__name__
        try:
            test(t, corpus)
        except NotImplementedError:
            failed += 1
            print(f"FAIL  {name}\n      -> tokenizer.py method not implemented yet")
        except AssertionError as e:
            failed += 1
            print(f"FAIL  {name}\n      -> {e}")
        except Exception as e:
            failed += 1
            print(f"FAIL  {name}\n      -> {type(e).__name__}: {e}")
        else:
            print(f"PASS  {name}")

    tiktoken_report(corpus, t)
    print()
    if failed:
        print(f"{failed}/{len(TESTS)} tests failing — back to tokenizer.py")
        return 1
    print(f"All {len(TESTS)} tests pass. Phase 1 contract satisfied.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
