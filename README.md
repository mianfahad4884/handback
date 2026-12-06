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
- Redacts secrets automatically.
- Caps at 150 lines so the new chat stays small.
- Marks guesses `(unverified)`.

## Comparison

| Tool | Saves to file | Redacts secrets | Resumes in any agent | Max lines |
|---|---|---|---|---|
| handback | yes | yes | yes | 150 |
| `/compact` | no | no | no | n/a |
| Manual notes | yes | manual | yes | unlimited |

## FAQ

**Q: Does it work with Cursor?** Yes. Use the `.cursor/rules/handoff.mdc` adapter.

**Q: What if HANDOFF.md is huge?** It is capped at 150 lines. Older content is archived.

**Q: Will it leak my API key?** No. It scans and redacts secrets.

**Q: Can I edit HANDOFF.md by hand?** Yes. It is plain Markdown.

**Q: Does it need a server?** No. It is a skill file.

**Q: How is this different from `/compact`?** `/compact` summarizes inside one chat. Handback moves context to a new chat.

**Q: What if the new agent disagrees with the handoff?** It verifies Key Files before acting.

**Q: Is it free?** Yes. MIT license.

## License

MIT. See [LICENSE](LICENSE).