# Handback

Save a long AI session into a `HANDOFF.md`. Resume it in a fresh chat without losing context.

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

## How it works

- Reads your session and writes one `HANDOFF.md` file.
- Archives the old one to `handoffs/` before overwriting.
- Redacts secrets automatically (scans for `sk-`, `ghp_`, `AKIA`, `password=`, `token=`, etc.).
- Caps at 150 lines so the new chat stays small.
- Marks guesses `(unverified)` so the new agent knows what is uncertain.
- Runs a deterministic validator (`validate_handoff.py`) as a mandatory gate — no handoff is saved until all quality checks pass.
- Works across tools: start in Claude Code, save, resume in Cursor or ChatGPT.

## Why not just use project memory?

Project memory (CLAUDE.md, Cursor rules, ChatGPT memory) stores **static** rules: coding style, project structure, conventions. It answers "how do I work in this repo?"

Handback stores **dynamic session state**: what you were doing, what you tried and failed, what the exact next step is. It answers "where did I leave off on this specific task?"

Project memory doesn't know that you spent 2 hours debugging a null pointer in `parseUser`, that `user.email` is the culprit, that you tried cookies and they failed, or that the fix is at line 87. Handback does.

Project memory is also tool-specific. Handback is portable — start in Claude Code, save, and resume in Cursor or ChatGPT using the same commands.

## Comparison

| Tool | Saves to file | Redacts secrets | Resumes in any agent | Max lines | Validates output |
|---|---|---|---|---|---|
| handback | yes | yes | yes | 150 | yes |
| `/compact` | no | no | no | n/a | no |
| Manual notes | yes | manual | yes | unlimited | no |

## FAQ

**Q: Does it work with Cursor?** Yes. Drop `adapters/handoff.mdc` into `.cursor/rules/`.

**Q: Does it work with ChatGPT?** Yes. Paste `adapters/chatgpt-prompt.md` into ChatGPT custom instructions.

**Q: What if HANDOFF.md is huge?** It is capped at 150 lines. Older content is archived.

**Q: Will it leak my API key?** No. It scans and redacts secrets. The validator blocks any file containing a secret.

**Q: Can I edit HANDOFF.md by hand?** Yes. It is plain Markdown. Run `python validate_handoff.py HANDOFF.md` to check your edits.

**Q: Does it need a server?** No. It is a skill file plus a Python validator.

**Q: How is this different from `/compact`?** `/compact` summarizes inside one chat. Handback moves context to a new chat.

**Q: What if the new agent disagrees with the handoff?** It verifies Key Files before acting.

**Q: Is it free?** Yes. MIT license.

## License

MIT. See [LICENSE](LICENSE).
