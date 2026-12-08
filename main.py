#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — make.fun entry generator.

Writes a paste-ready, reusable one-shot prompt formula for an AI coding
agent to ship a clean, bug-free TypeScript app in a single run.
Deterministic: same output on every run.
"""
import os

ENTRY = """ONE-SHOT TYPESCRIPT PROMPT — fill <BRACKETS>, paste, run once.
Build <APP_NAME>: <FEATURE>. Stack: TypeScript strict, pnpm, Vite + React.
HARD RULES: strict:true, noImplicitAny, noUncheckedIndexedAccess. NEVER any, `as` casts, @ts-ignore, @ts-expect-error, or `!`. Every function fully typed. Every failure returns Result<T,E> or a typed error — no silent catch, no console.log.
STRUCTURE: src/ split by feature, each file < 200 lines, pure functions first.
TESTS FIRST: vitest tests for every public function before implementation; cover empty, invalid, boundary input. Nothing ships below 90% branch coverage.
SHIP GATE — run in order, all must pass: 1) pnpm install 2) pnpm tsc --noEmit 3) pnpm eslint . --max-warnings 0 4) pnpm vitest run 5) pnpm build.
VERIFY FIRST: paste the last 10 lines of each gate's output + coverage table. Gate fails → fix the code, never relax the gate, never ship a TODO.
OUTPUT: file list, what changed, verification evidence.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(ENTRY, end="")
    print(f"\nWrote {path} ({len(ENTRY.encode('utf-8'))} bytes)")

if __name__ == "__main__":
    main()
