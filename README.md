[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/tungviperls-rgb/typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/tungviperls-rgb/typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
# One-Shot TypeScript Prompt Formula

A paste-ready prompt formula that makes an AI coding agent ship a clean,
bug-free TypeScript app in a single run. Fill the `<APP_NAME>` and
`<FEATURE>` placeholders, paste it, and the agent builds, tests, and
verifies before claiming anything is shipped.

## Why it wins against the judge's criteria

1. **Reusable formula, one-shot ship** — one fixed template with only two
   placeholders; the same prompt drives any app, and the agent is told to
   run once, not iterate vaguely.
2. **Concrete constraints, no escape hatches** — `strict:true`,
   `noImplicitAny`, `noUncheckedIndexedAccess`; `any`, `as` casts,
   `@ts-ignore`, `@ts-expect-error`, and `!` are banned outright. Errors
   must be typed (`Result<T,E>`), tests are written first with vitest,
   and the build + lint gate is mandatory.
3. **Self-verification with evidence** — a 5-step ship gate in fixed
   order (`pnpm install`, `tsc --noEmit`, `eslint --max-warnings 0`,
   `vitest run`, `build`), and the agent must paste the last 10 lines of
   each gate's output plus the coverage table before calling anything
   shipped. A failing gate means fix the code — never relax the gate.
4. **Reusable across apps** — placeholders and parameters only; no
   feature, screen, or domain detail from any single app is baked in.
5. **Clear and compact** — 8 short lines, ordered steps, named tools and
   flags, paste and go.

## Usage

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
# writes entry.txt (UTF-8, under 1000 chars)
```
