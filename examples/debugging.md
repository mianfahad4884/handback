# HANDOFF

## Goal
Fix the null pointer crash in parseUser when email is missing.

## Current Status
Crash reproduced. Root cause found. Fix not yet applied.

## Done
- [x] Reproduced in tests/test_parse.py:14
- [x] Traced to src/parser.py:88 — parseUser

## Decisions and Why
- Decision: guard with if user.email. Why: minimal change. Alternative rejected: default to empty string (breaks anonymous users).

## Failed Attempts (do not retry)
- Tried defaulting email to "". Failed because downstream expects None for anonymous users.

## Open Questions
- Should anonymous users skip email validation entirely? Who can answer: user. (unverified)

## Key Files
- src/parser.py:88 — parseUser — crashes on None email

## Key Commands
- `pytest tests/test_parse.py -k missing_email`

## Exact Next Step
Add `if user.email is None: return None` at src/parser.py:87.

## Warnings
- Do not change the return type; callers expect None.
