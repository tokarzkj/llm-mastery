.PHONY: all test smoke clean

all: smoke test

test:
	python3 tests/test_tokenizer.py

smoke:
	python3 -c "from tokenizer import BPETokenizer; t = BPETokenizer(); t.train('the theory of the theater is thrilling', 262); print('merges:', t.merges)"

clean:
	rm -rf __pycache__ tests/__pycache__
