#!/usr/bin/env python3
"""Entry for make.fun: One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula (under 1000 chars) a developer pastes
to an AI coding agent to ship a clean, zero-bug TypeScript app in one
shot: agent role, concrete non-negotiable engineering constraints
(strict typing, no escape hatches, explicit error handling, tests,
build+lint gate), a verification loop with proof before claiming
shipped, and [BRACKET] placeholders so it adapts to any project.
Stdlib only."""

import os
import sys
from pathlib import Path

LINE = 'ROLE: You are a senior TypeScript engineer building [APP] with [STACK]. RULES (non-negotiable): strict mode on; no any, unknown casts, or @ts-ignore; every function has explicit types and return types; errors use Result types, never silent catch; API boundaries typed end-to-end (zod); no console.log in shipped code; every module has Vitest tests for happy + error paths; gate: npm run build && npm run lint && npm test must all pass. BUILD: [FEATURES]. VERIFY BEFORE CLAIMING SHIPPED: re-run the full gate, paste its passing output, list files changed, and demo the happy path plus one failure path. If anything fails, fix and re-run — never claim shipped on a red gate. Replace [BRACKETS] per project.'

MAX_CHARS = 1000


def main() -> int:
    line = LINE
    if not line.strip():
        print("error: line is empty or whitespace only", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: text is {len(line)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    os.chmod(out, 0o644)
    # Round-trip check: what landed on disk must be byte-identical to LINE.
    written = out.read_text(encoding="utf-8")
    if written != line:
        print("error: written file does not match LINE", file=sys.stderr)
        return 1
    if written.endswith("\n") or written.endswith("\r"):
        print("error: written file has a trailing newline", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
