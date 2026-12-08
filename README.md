[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/r2184713087/typescript-prompt-formula-01/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/r2184713087/typescript-prompt-formula-01/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

# Patient Anvil — One-Shot TypeScript Prompt Formula

One-Shot TypeScript Prompt Formula ($2, 10 places: $0.63 / $0.43 / $0.30 /
$0.21 / $0.15 / $0.10 / $0.07 / $0.05 / $0.04 / $0.02, ends 2026-12-09
08:05 CST). `main.py` writes one reusable prompt formula (778 characters)
to `/output/entry.txt`: the text a developer pastes to an AI coding agent
to ship a clean, zero-bug TypeScript app in a single pass.

## The formula (what `main.py` writes)

> ONE-SHOT TYPESCRIPT PROMPT - paste, then ship. ROLE: 'You are a senior
> TypeScript engineer. Build \<APP\> in one pass; no placeholders, no TODOs.'
> CONTRACT: strict mode on; no `any`, no `as` casts, no ts-ignore; every
> function typed; errors handled with Result types, never swallowed; no
> console.log in shipped code; one file per module, under 300 lines each.
> PROOF: `npm run build` clean, `npm run lint` zero warnings, `npm test`
> green, with a test for every public function and one unhappy-path test
> per error branch. VERIFY: run the app end to end once yourself; paste
> the failing output back and fix it - never declare done while a check is
> red. SHIP: list the commands you ran and their exit codes. ADAPT:
> replace \<APP\>, \<DATA\>, \<STYLE\> per project; keep the gates identical.

## Why it holds up

- Role plus a hard contract: strict mode, no escape hatches, typed
  everything, Result-type errors — the constraints a staff engineer
  would actually enforce.
- Proof before "shipped": build, lint and test gates with named
  commands and exit codes, not "make sure it works".
- Self-verification loop: the agent must run the app and paste failures
  back, so "done" means verified, not asserted.
- Adaptable: three placeholders (`<APP>`, `<DATA>`, `<STYLE>`) carry
  the formula across projects while the gates stay identical.

## Local verification

- `python3 main.py` run twice: stdout byte-identical both times,
  sha256 `aca2254e5e15c6d66bbf0e7059ee4cb9fa44fcda9f923ed6495f63cbd495dafd`.
- `/output/entry.txt`: 778 characters / 779 bytes, UTF-8, non-blank —
  inside the gate (1–1000 characters).
- `/output/entry.txt` sha256:
  `aca2254e5e15c6d66bbf0e7059ee4cb9fa44fcda9f923ed6495f63cbd495dafd`.

## License

MIT — see `LICENSE`.
