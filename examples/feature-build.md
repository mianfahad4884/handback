# HANDOFF

## Goal
Add dark mode toggle to the settings page.

## Current Status
Toggle UI done. Persistence not wired.

## Done
- [x] Toggle component in src/components/Settings.tsx:42 — DarkModeToggle
- [x] CSS variables in src/styles/theme.css:1 — theme

## Decisions and Why
- Decision: store preference in localStorage. Why: no backend change needed. Alternative rejected: cookie (SSR reads stale value).

## Failed Attempts (do not retry)
- Tried cookie storage. Failed because SSR reads stale value. Do not retry unless SSR is removed.

## Open Questions
- Should system preference override saved choice? Who can answer: user. (unverified)

## Key Files
- src/components/Settings.tsx:42 — DarkModeToggle — renders toggle
- src/hooks/useTheme.ts:10 — useTheme — reads/writes theme

## Key Commands
- `npm run dev`

## Exact Next Step
Wire useTheme to read/write localStorage in src/hooks/useTheme.ts:15.

## Warnings
- Theme flash on first load; may need inline script. (unverified)
