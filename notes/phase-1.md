# Phase 1 — What I Built and How It Works

Write this in your own words, from memory, after all 5 tests pass and
*before* watching the tokenizer video. Mechanical explanations — what each
line does and why it must be that way. No fair paraphrasing the video;
this is about **your** implementation.

## train(), mechanically

Walk through one full loop iteration: what the sequence looks like before
and after. Include: how bytes become ids, how the count dict is built, how
the winner is chosen, what the guard checks, how vocab grows, and how the
sequence gets rewritten.

>
>

## What you got for free

The 256 base tokens were never trained. What does that buy the algorithm
(losslessness, coverage of any string), and what does it cost?

>
>

## encode(), and why rank order

Why does encode replay merges in creation order? Show the dependency chain
with your own smoke-test tokens ("th"/"the"/" the"). What would go wrong
scanning the text for vocab matches instead?

>
>

## decode(), and why merges are never needed

Decode iterates the id list and dereferences vocab — no merge rules at all.
Why is that sufficient? (Hint: what did training flatten?)

>
>

## Numbers

Your compression on the corpus: ___×. o200k_base on the same corpus: ___×.
Explain the gap in one sentence.

>
>

## After the video (fill in later)

What does Karpathy's production tokenizer do that yours doesn't? For each:
what problem does it solve, and would YOUR corpus have hit it?

- regex pre-tokenization:
- byte↔unicode remapping:
- special tokens:

## Still fuzzy

-
