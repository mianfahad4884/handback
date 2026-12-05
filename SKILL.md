---
name: handback
description: >
  Use this skill when the user wants to save a long AI session into a HANDOFF.md
  and resume it in a fresh chat without losing context. Trigger phrases: "save handoff",
  "create handoff", "handback", "make a handoff", "resume from handoff", "continue
  from handoff", "load handoff". Two modes: SAVE (write HANDOFF.md from current
  session) and RESUME (read HANDOFF.md and continue work). Never invent facts;
  mark guesses "(unverified)".
---

# Handback

## SAVE mode

Trigger: user says "save handoff", "create handoff", "handback", or similar.

Steps:
1. If `HANDOFF.md` exists, copy it to `handoffs/YYYY-MM-DD-HHMM.md` first.
2. Scan the conversation for secrets. Redact as `[REDACTED]`.
3. Write `HANDOFF.md` using the template below. Max 150 lines.
4. Run `python validate_handoff.py HANDOFF.md`. If it exits non-zero, read the failures, fix them, and re-run. Repeat until exit 0.
5. Report "Handoff saved."

## RESUME mode

Trigger: user says "resume from handoff", "continue from handoff", "load handoff".

Steps:
1. Read `HANDOFF.md`. If missing, say "No HANDOFF.md found."
2. Read the files listed in "Key Files" to confirm state.
3. Summarize goal + exact next step in 3 lines.
4. Ask user to confirm before doing work.

## HANDOFF.md template

```markdown
# HANDOFF

## Goal
One sentence. The outcome, not the activity. Must contain a verb and a noun.

## Current Status
What works now. What is broken. One short paragraph. Max 3 sentences.

## Done
- [x] <verb> <thing> in <path>:<line> — <function_name>

## Decisions and Why
- Decision: <X>. Why: <Y>. Alternative rejected: <Z>.

## Failed Attempts (do not retry)
- Tried <X>. Failed because <Y>. Do not retry unless <Z>.

## Open Questions
- <Question>. Who can answer: <user|docs|code>. (unverified) if guess.

## Key Files
- <path>:<line> — <function_name> — <what it does>

## Key Commands
- `<exact command, copy-paste ready>`

## Exact Next Step
One action. Format: "<verb> <thing> at <path>:<line>." No ambiguity.

## Warnings
- <specific risk or redacted secret>
```

## Rules

### Specificity (zero tolerance for vagueness)
- Every "Done" item MUST include a file path with line number and function name.
- Every "Key Files" entry MUST include path:line, function name, and description.
- Every "Key Commands" entry MUST be a complete, copy-paste-ready command.
- "Exact Next Step" MUST name a file, a function, and a specific action.
- FORBIDDEN words in any section: "investigate", "look into", "handle edge cases", "fix stuff", "working on it", "TBD", "stuff", "things", "various".
- If you cannot be specific, write "(unverified)" next to the guess and explain why.

### Line budget
- Total: max 150 lines.
- Goal: 1-2 lines. Current Status: 1-3 lines. Done: max 10 items. Decisions: max 5 items.
- Failed Attempts: max 5 items. Open Questions: max 5 items. Key Files: max 8 items.
- Key Commands: max 5 items. Exact Next Step: 1-2 lines. Warnings: max 5 items.

### Secrets (mandatory scan)
- Scan the conversation for these patterns: `sk-`, `ghp_`, `AKIA`, `password=`, `token=`, `secret=`, `api_key`, `Bearer `.
- Redact any match as `[REDACTED]` in HANDOFF.md.
- If a secret was in the conversation, add a Warning: "Secret redacted from <context>."

### Guesses
- Any statement not directly observed in code or conversation MUST be marked "(unverified)".
- If you are unsure whether something is a guess, mark it "(unverified)".

### Archive
- If `HANDOFF.md` exists, copy to `handoffs/YYYY-MM-DD-HHMM.md` before overwriting. Never skip this step.

## Quality checklist (must all pass before finishing)

- [ ] Goal is one sentence with a verb and a noun stating an outcome.
- [ ] Current Status states what works and what is broken.
- [ ] Every Done item has path:line and function name.
- [ ] Every Decision has Why and rejected alternative.
- [ ] Every Failed Attempt has a reason and a "do not retry unless" clause.
- [ ] Every Key File has path:line, function name, and description.
- [ ] Every Key Command is copy-paste ready.
- [ ] Exact Next Step names a file, function, and action.
- [ ] No forbidden words present.
- [ ] No secrets present (scanned).
- [ ] All guesses marked "(unverified)".
- [ ] Total lines <= 150.
- [ ] Archive step completed if HANDOFF.md existed.

If ANY item fails: fix the specific failure, then re-run the ENTIRE checklist. Do not report "Handoff saved" until all pass.

## What NOT to include

- Full file contents (use paths + line numbers).
- Chat history or pleasantries.
- Unverified facts without the (unverified) tag.
- Secrets, tokens, keys, passwords.