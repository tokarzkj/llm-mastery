---
description: Update the SESSION.md handoff and wrap up the working session
---

We are ending the working session. Update `SESSION.md` at the repo root
(create it if missing; it is gitignored and must stay that way):

1. Replace the "Where we left off" section with today's date and the precise
   current state: what is done and verified, what is next as a numbered list,
   key decisions or mental models to retain, and any environment quirks hit
   this session.
2. Keep the existing "How to resume" header and Ops/Conventions sections
   accurate — fix them if anything changed (paths, aliases, services).
3. Do NOT commit `SESSION.md` itself (it is gitignored). Only commit source
   changes if I explicitly ask.

Then print a short handoff summary to me:
- one-line state
- the next 1–3 actions
- how to resume: run `opencode --continue` from the directory this session
  started in (or `opencode --resume` for a picker); if that fails, open a
  fresh session anywhere in this repo and ask to catch up — the
  session-recovery skill reads SESSION.md.

$ARGUMENTS
