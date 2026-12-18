.PHONY: all test smoke data clean

PY := $(if $(wildcard .venv/bin/python),.venv/bin/python,python3)

all: smoke test

data:
	./data/get_data.sh

test:
	$(PY) tests/test_tokenizer.py

smoke:
	$(PY) -c "from tokenizer import BPETokenizer; t = BPETokenizer(); t.train('the theory of the theater is thrilling', 262); print('merges:', t.merges); print('tokens:', {i: b.decode('utf-8', errors='replace') for i, b in t.vocab.items() if i >= 256})"

clean:
	rm -rf __pycache__ tests/__pycache__
