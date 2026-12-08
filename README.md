# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/layerport/one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/layerport/one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in a single pass. It sets the agent's role, names strict typing, explicit error handling, tests, and a clean build + lint gate as non-negotiable, and tells the agent how to verify its own work and what proof to show before calling the app shipped. Placeholders (`[PROJECT]`, `[FEATURE]`, `[SCOPE]`) keep it reusable across projects.

Run `python3 main.py` with `MAKEFUN_OUTPUT_DIR` set; it writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt` (no trailing newline).

## The formula

> Build [PROJECT]: [FEATURE]. You are a senior TypeScript engineer. Ship it in one pass, zero bugs. RULES: strict mode on; explicit types everywhere — no any, no as-casts, no // @ts-ignore, no non-null assertions. Handle every error explicitly: no silent catch, no empty fallback; return typed Result<T, E> for fallible ops. Validate all external input at the boundary. Keep functions small and single-purpose; delete dead code, leave no TODOs. Write tests for every public function and every error path before shipping. GATE (non-negotiable): npm run build + npm run lint + npm test must all pass with zero warnings; fix, never suppress. VERIFY: re-run the gate, run the app end-to-end for [FEATURE], and report: build/lint/test output, the feature working, and any failing case you fixed. Only call it shipped when the gate is green and the proof is shown. Variants: [SCOPE: minimal|full] — minimal skips UI polish, never the tests or gate.

## License

MIT — see [LICENSE](LICENSE).
