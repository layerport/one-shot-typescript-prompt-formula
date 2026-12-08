#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, stdlib only, no network, no randomness, no clock.
The formula is a paste-ready prompt a developer hands to an AI coding
agent to ship a clean, zero-bug TypeScript app in a single pass.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Build [PROJECT]: [FEATURE]. You are a senior TypeScript engineer. "
    "Ship it in one pass, zero bugs. RULES: strict mode on; explicit types "
    "everywhere \u2014 no any, no as-casts, no // @ts-ignore, no non-null "
    "assertions. Handle every error explicitly: no silent catch, no empty "
    "fallback; return typed Result<T, E> for fallible ops. Validate all "
    "external input at the boundary. Keep functions small and "
    "single-purpose; delete dead code, leave no TODOs. Write tests for "
    "every public function and every error path before shipping. GATE "
    "(non-negotiable): npm run build + npm run lint + npm test must all "
    "pass with zero warnings; fix, never suppress. VERIFY: re-run the "
    "gate, run the app end-to-end for [FEATURE], and report: build/lint/"
    "test output, the feature working, and any failing case you fixed. "
    "Only call it shipped when the gate is green and the proof is shown. "
    "Variants: [SCOPE: minimal|full] \u2014 minimal skips UI polish, never "
    "the tests or gate."
)


def main() -> int:
    # Gate: the entry must be 1-1000 characters, non-whitespace, UTF-8.
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError(f"entry length out of gate: {len(ENTRY)} chars")
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8", newline="")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
