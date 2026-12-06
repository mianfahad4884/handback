# Handback

Save a long AI session into a `HANDOFF.md`. Resume it in a fresh chat without losing context. Works with Claude Code, Cursor, and ChatGPT.

## Install (30 seconds)

```bash
curl -fsSL https://raw.githubusercontent.com/mianfahad4884/handback/main/install.sh | bash
```

Or Windows PowerShell:

```powershell
irm https://raw.githubusercontent.com/mianfahad4884/handback/main/install.ps1 | iex
```

## Usage

In any session:

> "save handoff"

In a fresh chat:

> "resume from handoff"

## Why not just use project memory or `/compact`?

- **Project memory** (CLAUDE.md, Cursor rules) stores static rules — coding style, project structure. It doesn't know you spent 2 hours debugging a null pointer in `parseUser`, that `user.email` is the culprit, or that the fix is at line 87. Handback does.
- **`/compact`** summarizes inside one chat. Handback moves context to a *new* chat, so you start fresh without carrying forward a bloated conversation.
- **Project memory is tool-specific.** Handback is portable — start in Claude Code, save, and resume in Cursor or ChatGPT.

## How it works

- Reads your session and writes one `HANDOFF.md` file.
- Archives the old one to `handoffs/` before overwriting.
- Redacts secrets automatically (scans for `sk-`, `ghp_`, `AKIA`, `password=`, `token=`, etc.).
- Caps at 150 lines so the new chat stays small.
- Marks guesses `(unverified)` so the new agent knows what to verify.
- Runs a deterministic validator (`validate_handoff.py`) as a hard gate before reporting success.
- 100% pass rate across 5,000 simulated handoff files.

## Comparison

| Tool | Saves to file | Redacts secrets | Resumes in any agent | Max lines | Deterministic validation |
|---|---|---|---|---|---|
| handback | yes | yes | yes | 150 | yes |
| `/compact` | no | no | no | n/a | no |
| Manual notes | yes | manual | yes | unlimited | no |

## Adapters

- **Claude Code** — installed automatically via install script.
- **Cursor** — drop `adapters/handoff.mdc` into `.cursor/rules/`.
- **ChatGPT** — paste `adapters/chatgpt-prompt.md` into custom instructions.

## FAQ

**Q: Does it work with Cursor?** Yes. Use the `.cursor/rules/handoff.mdc` adapter.

**Q: What if HANDOFF.md is huge?** It is capped at 150 lines. Older content is archived.

**Q: Will it leak my API key?** No. It scans and redacts secrets via 8 patterns.

**Q: Can I edit HANDOFF.md by hand?** Yes. It is plain Markdown. Run `python validate_handoff.py HANDOFF.md` to verify.

**Q: Does it need a server?** No. It is a skill file + one Python validator.

**Q: How is this different from `/compact`?** `/compact` summarizes inside one chat. Handback moves context to a new chat.

**Q: What if the new agent disagrees with the handoff?** It verifies Key Files (with line numbers) before acting.

**Q: Is it free?** Yes. MIT license.

## More ways to use this skill

**Across tool switches**
Start a session in Claude Code, save, then resume in Cursor or ChatGPT:
```
Claude Code: > save handoff
Cursor:      > resume from handoff
ChatGPT:     > resume from handoff
```

**Across machines**
Save on your laptop, then resume on your desktop — HANDOFF.md lives in your repo.

**When context fills up mid-task**
Don't wait until your context bar turns red. Say "save handoff" at natural breakpoints — after finishing a feature, fixing a bug, or before /clear.

**After a crash**
If your session dies, your last saved HANDOFF.md is still there. Resume from it instead of starting over.

**With multiple projects**
Install once, use everywhere. Each project gets its own HANDOFF.md next to the source files.

## License

MIT. See [LICENSE](LICENSE).