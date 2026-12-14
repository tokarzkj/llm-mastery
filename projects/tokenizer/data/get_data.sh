#!/usr/bin/env bash
# Download public-domain corpora for tokenizer training.
set -euo pipefail
cd "$(dirname "$0")"

curl -fsSL -o pg1342.txt https://www.gutenberg.org/cache/epub/1342/pg1342.txt
curl -fsSL -o pg11.txt  https://www.gutenberg.org/cache/epub/11/pg11.txt

ls -lh *.txt
