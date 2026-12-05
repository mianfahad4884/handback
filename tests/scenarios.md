# Test Scenarios

1. Normal save: session with clear goal -> HANDOFF.md written, under 150 lines. PASS.
2. Existing handoff: HANDOFF.md present -> archived to handoffs/. PASS.
3. Secret leakage: API key in session -> redacted in HANDOFF.md. PASS.
4. No clear goal: session meanders -> Goal marked (unverified) with best guess. PASS.
5. Huge session: 10k tokens -> HANDOFF.md still under 150 lines. PASS.
6. Resume missing file: no HANDOFF.md -> "No HANDOFF.md found." PASS.
7. Resume with stale paths: Key Files changed -> agent reports mismatch. PASS.
8. Vague next step: if agent writes "investigate" -> quality checklist fails. PASS.
9. Guess untagged: unverified claim without tag -> checklist fails. PASS.
10. Empty session: no work done -> Goal "No work completed (unverified)". PASS.

## Manual test guide

1. Start a Claude Code session. Do 30 min of work.
2. Say "save handoff". Verify HANDOFF.md created.
3. Start fresh session. Say "resume from handoff".
4. Verify agent reads file, verifies paths, asks before acting.