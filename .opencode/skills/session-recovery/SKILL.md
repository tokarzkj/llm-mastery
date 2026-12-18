---
name: session-recovery
description: Reconstruct working state for the LLM Mastery learning journal after a break or lost session. Use when the user asks where they left off, wants to resume or catch up, mentions SESSION.md, or says a previous opencode session was lost.
---

# Session Recovery

Reconstruct context for this repo from local, gitignored state — this works
even in a brand-new session with no memory of previous conversations.

## Steps

1. Read `AGENTS.md` at the repo root if present, and follow its tutoring
   rules for the rest of the session (attribution, struggle ladder).
2. Read `SESSION.md` at the repo root. It contains the "Where we left off"
   handoff (date, done-list, next steps, retained mental models) plus Ops
   quirks and repo conventions. This is the primary source. If it does not
   exist, say so and offer to create one once this session's work is done.
3. Cross-check with git: `git log --oneline -10` and `git status --short`
   (uncommitted work in progress matters).
4. Skim `LOG.md` tail for the most recent weekly entries, if present.
5. If the handoff names a verification command (e.g. `make smoke`,
   `make test` in a subdirectory), run it to confirm the recorded state
   still matches reality.
6. Report to the user, in this order:
   - one-paragraph state summary (what's done, what's mid-flight)
   - the numbered next actions from SESSION.md
   - anything the verification run contradicted

Use ONLY for session-state recovery in this repo — not for general
questions about the curriculum.
