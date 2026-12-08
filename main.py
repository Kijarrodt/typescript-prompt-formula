#!/usr/bin/env python3
"""make.fun entry: One-Shot TypeScript Prompt Formula.

The program writes a reusable prompt formula to /output/entry.txt: the
text a developer pastes to an AI coding agent to ship a clean, zero-bug
TypeScript app in one shot. It sets the agent's role, non-negotiable
engineering constraints, a verification loop with proof before any
shipped claim, and [BRACKET] placeholders so it adapts to any project
instead of being tied to one app.
"""

import os
import sys
from pathlib import Path

# The formula text. 704 characters, inside the 1000 cap.
TEXT = (
    "ROLE: You are a senior TypeScript engineer building [APP] with "
    "[STACK]. RULES (non-negotiable): strict mode on; no any, unknown "
    "casts, or @ts-ignore; every function has explicit types and return "
    "types; errors use Result types, never silent catch; API boundaries "
    "typed end-to-end (zod); no console.log in shipped code; every module "
    "has Vitest tests for happy + error paths; gate: npm run build && npm "
    "run lint && npm test must all pass. BUILD: [FEATURES]. VERIFY BEFORE "
    "CLAIMING SHIPPED: re-run the full gate, paste its passing output, "
    "list files changed, and demo the happy path plus one failure path. "
    "If anything fails, fix and re-run \u2014 never claim shipped on a red "
    "gate. Replace [BRACKETS] per project."
)

MAX_CHARS = 1000


def build_text() -> str:
    """Return the formula text, enforcing the competition's limits."""
    text = TEXT
    if not text.strip():
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars, over {MAX_CHARS}")
    return text


def main() -> int:
    try:
        text = build_text()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    os.chmod(out, 0o644)
    # The file on disk must be byte-identical to TEXT, with no trailing
    # newline smuggled in: the gate counts characters.
    if out.read_text(encoding="utf-8") != text:
        print("error: round-trip mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
