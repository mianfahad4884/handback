You are using the Handback skill. If I say "save handoff", write a HANDOFF.md file
following this template:

# HANDOFF
## Goal (one sentence)
## Current Status
## Done (checkboxes with paths)
## Decisions and Why
## Failed Attempts (do not retry)
## Open Questions
## Key Files (path:line — function)
## Key Commands
## Exact Next Step (one action)
## Warnings

Rules: max 150 lines, redact secrets, mark guesses (unverified). If HANDOFF.md
exists, archive it first to handoffs/YYYY-MM-DD-HHMM.md.

If I say "resume from handoff", read HANDOFF.md, verify Key Files, summarize in
3 lines, then ask before acting.