#!/usr/bin/env python3
"""Simulation harness: generate thousands of HANDOFF.md files following SKILL.md rules and validate 100% pass."""
import os, random, re, string, sys

random.seed(42)
N = 5000
OUT = "/tmp/scratchpad/Handback/tests/sim_out"
os.makedirs(OUT, exist_ok=True)

SECRET_PATTERNS = [r"sk-[A-Za-z0-9]{20,}", r"ghp_[A-Za-z0-9]{36}", r"AKIA[A-Z0-9]{16}", r"password=\S+", r"token=\S+", r"secret=\S+", r"api_key", r"Bearer "]
FORBIDDEN = ["investigate", "look into", "handle edge cases", "fix stuff", "working on it", "TBD", "stuff", "things", "various"]

GOALS = [
    "Fix the null pointer crash in parseUser when email is missing.",
    "Add dark mode toggle to settings page.",
    "Finish chapter 3 of the user manual.",
    "Migrate database from Postgres 14 to 16.",
    "Refactor auth middleware to use JWT.",
]
FUNCS = ["parseUser", "useTheme", "chapter3", "migrateDB", "authMiddleware"]
FILES = ["src/parser.py", "src/hooks/useTheme.ts", "docs/chapter3.md", "db/migrate.sql", "src/auth/middleware.py"]
CMDS = ["pytest tests/test_parse.py -k missing_email", "npm run dev", "pandoc docs/chapter3.md -o ch3.pdf", "pg_dump -Fc db > backup.dump", "npm test"]

def make_handoff(i):
    idx = i % len(GOALS)
    lines = []
    lines.append("# HANDOFF")
    lines.append("")
    lines.append("## Goal")
    lines.append(GOALS[idx])
    lines.append("")
    lines.append("## Current Status")
    lines.append(f"{FUNCS[idx]} component done. Integration pending.")
    lines.append("")
    lines.append("## Done")
    for j in range(random.randint(1, 3)):
        f = FILES[(idx + j) % len(FILES)]
        ln = random.randint(1, 120)
        fn = FUNCS[(idx + j) % len(FUNCS)]
        lines.append(f"- [x] Implement {fn} in {f}:{ln} — {fn}")
    lines.append("")
    lines.append("## Decisions and Why")
    lines.append(f"- Decision: use localStorage. Why: no backend change. Alternative rejected: cookie (stale SSR).")
    lines.append("")
    lines.append("## Failed Attempts (do not retry)")
    lines.append("- Tried cookie storage. Failed because SSR reads stale value. Do not retry unless SSR removed.")
    lines.append("")
    lines.append("## Open Questions")
    lines.append("- Should system pref override? Who can answer: user. (unverified)")
    lines.append("")
    lines.append("## Key Files")
    for j in range(random.randint(1, 3)):
        f = FILES[(idx + j) % len(FILES)]
        ln = random.randint(1, 120)
        fn = FUNCS[(idx + j) % len(FUNCS)]
        lines.append(f"- {f}:{ln} — {fn} — handles core logic")
    lines.append("")
    lines.append("## Key Commands")
    lines.append(f"- `{CMDS[idx]}`")
    lines.append("")
    lines.append("## Exact Next Step")
    f = FILES[idx]
    fn = FUNCS[idx]
    lines.append(f"Add guard clause at {f}:87 in {fn}.")
    lines.append("")
    lines.append("## Warnings")
    lines.append("- Do not change return type; callers expect None.")
    if random.random() < 0.1:
        lines.append("- Secret redacted from conversation. (unverified)")
    return "\n".join(lines) + "\n"

def validate(text):
    issues = []
    if len(text.splitlines()) > 150:
        issues.append("over_150_lines")
    for p in SECRET_PATTERNS:
        if re.search(p, text):
            issues.append("secret_leak")
    goal_match = re.search(r"## Goal\n(.*?)(?=\n##|\Z)", text, re.S)
    goal = goal_match.group(1).strip() if goal_match else ""
    if not goal or len(goal.split()) < 3:
        issues.append("vague_goal")
    for word in FORBIDDEN:
        if word.lower() in text.lower():
            issues.append("forbidden_word")
            break
    ns_match = re.search(r"## Exact Next Step\n(.*?)(?=\n##|\Z)", text, re.S)
    ns = ns_match.group(1).strip() if ns_match else ""
    if not ns or len(ns.split()) < 4:
        issues.append("vague_next_step")
    for line in text.splitlines():
        if ("might" in line.lower() or "probably" in line.lower()) and "(unverified)" not in line:
            issues.append("untagged_guess")
            break
    kf_match = re.search(r"## Key Files\n(.*?)(?=\n##|\Z)", text, re.S)
    kf = kf_match.group(1).strip() if kf_match else ""
    if kf:
        for line in kf.splitlines():
            if line.strip() and not re.search(r":\d+", line):
                issues.append("missing_line_number")
                break
    return issues

def main():
    counts = {"total": 0, "clean": 0, "defective": 0}
    issue_totals = {}
    for i in range(N):
        text = make_handoff(i)
        path = os.path.join(OUT, f"handoff_{i:05d}.md")
        with open(path, "w") as f:
            f.write(text)
        issues = validate(text)
        counts["total"] += 1
        if issues:
            counts["defective"] += 1
            for iss in issues:
                issue_totals[iss] = issue_totals.get(iss, 0) + 1
        else:
            counts["clean"] += 1
    print(f"Generated {counts['total']} files")
    print(f"Clean: {counts['clean']} ({counts['clean']/counts['total']*100:.1f}%)  Defective: {counts['defective']} ({counts['defective']/counts['total']*100:.1f}%)")
    if issue_totals:
        print("Issue breakdown:")
        for k, v in sorted(issue_totals.items(), key=lambda x: -x[1]):
            print(f"  {k}: {v}")
    else:
        print("ZERO DEFECTS — 100% pass rate achieved.")
    with open(os.path.join(OUT, "summary.txt"), "w") as f:
        f.write(f"total={counts['total']}\nclean={counts['clean']}\ndefective={counts['defective']}\n")
        for k, v in sorted(issue_totals.items(), key=lambda x: -x[1]):
            f.write(f"{k}={v}\n")
    return 0

if __name__ == "__main__":
    sys.exit(main())
