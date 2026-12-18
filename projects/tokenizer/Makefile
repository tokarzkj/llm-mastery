.PHONY: all test smoke data clean

all: smoke test

data:
	./data/get_data.sh

test:
	python3 tests/test_tokenizer.py

smoke:
	python3 -c "from tokenizer import BPETokenizer; t = BPETokenizer(); t.train('the theory of the theater is thrilling', 262); print('merges:', t.merges); print('tokens:', {i: b.decode('utf-8', errors='replace') for i, b in t.vocab.items() if i >= 256})"

clean:
	rm -rf __pycache__ tests/__pycache__
