#!/usr/bin/env python3
"""Handback validator — mandatory gate for SAVE mode. Exit 0 = pass, exit 1 = fail."""
import re, sys

SECRET_PATTERNS = [
    r"sk-[A-Za-z0-9]{20,}", r"ghp_[A-Za-z0-9]{36}", r"AKIA[A-Z0-9]{16}",
    r"password=\S+", r"token=\S+", r"secret=\S+", r"api_key", r"Bearer ",
]
FORBIDDEN = ["investigate", "look into", "handle edge cases", "fix stuff",
             "working on it", "TBD", "stuff", "things", "various"]

def validate(text):
    issues = []
    lines = text.splitlines()
    if len(lines) > 150:
        issues.append(f"over_150_lines ({len(lines)})")
    for p in SECRET_PATTERNS:
        if re.search(p, text):
            issues.append(f"secret_leak ({p})")
    goal_m = re.search(r"## Goal\n(.*?)(?=\n##|\Z)", text, re.S)
    goal = goal_m.group(1).strip() if goal_m else ""
    if not goal or len(goal.split()) < 3:
        issues.append("vague_goal")
    for word in FORBIDDEN:
        if word.lower() in text.lower():
            issues.append(f"forbidden_word ({word})")
            break
    ns_m = re.search(r"## Exact Next Step\n(.*?)(?=\n##|\Z)", text, re.S)
    ns = ns_m.group(1).strip() if ns_m else ""
    if not ns or len(ns.split()) < 4:
        issues.append("vague_next_step")
    for line in lines:
        if ("might" in line.lower() or "probably" in line.lower()) and "(unverified)" not in line:
            issues.append("untagged_guess")
            break
    kf_m = re.search(r"## Key Files\n(.*?)(?=\n##|\Z)", text, re.S)
    kf = kf_m.group(1).strip() if kf_m else ""
    if kf:
        for line in kf.splitlines():
            if line.strip() and not re.search(r":\d+", line):
                issues.append("missing_line_number")
                break
    for section in ["## Goal", "## Current Status", "## Done", "## Decisions and Why",
                    "## Failed Attempts (do not retry)", "## Open Questions", "## Key Files",
                    "## Key Commands", "## Exact Next Step", "## Warnings"]:
        if section not in text:
            issues.append(f"missing_section ({section})")
    return issues

def main():
    if len(sys.argv) < 2:
        print("Usage: validate_handoff.py <path_to_HANDOFF.md>")
        sys.exit(2)
    path = sys.argv[1]
    try:
        with open(path) as f:
            text = f.read()
    except FileNotFoundError:
        print(f"FAIL: {path} not found")
        sys.exit(1)
    issues = validate(text)
    if issues:
        print("FAIL:")
        for iss in issues:
            print(f"  - {iss}")
        sys.exit(1)
    print("PASS: HANDOFF.md meets all quality checks.")
    sys.exit(0)

if __name__ == "__main__":
    main()
PYEOF