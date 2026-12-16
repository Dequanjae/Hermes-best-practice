---
name: engineering-workflow
description: Use when coding. Keep scope small and evidence concrete.
version: 0.1.0
author: Dequanjae, Hermes Agent (adapted from Shayan Rais)
license: MIT
platforms: [linux, macos, windows]
---

# Engineering Workflow

## When to Use
Use for a scoped code change, bug fix, or review. Do not add a second tracking system for a one-step task.

## Procedure
1. Read the project context and relevant code with `read_file` and `search_files`. Identify callers and current behavior.
2. State the requested outcome, affected scope, and any blocker. Reuse existing helpers before adding code or dependencies.
3. Reproduce a reported defect before changing it. Fix the shared cause rather than patching one caller’s symptom.
4. Make the smallest coherent change. Keep unrelated cleanup out of the diff.
5. Run the smallest meaningful check using `terminal`. For a user interface, inspect the real renderer when claiming visual correctness.
6. Report the actual result and remaining limits. Do not claim a test or check that did not run.

## Pitfalls
- Planning, scaffolding, or a passing parser is not the requested working result.
- Do not silently publish, purchase, delete, or alter another agent’s settings.
- This procedure is guidance, not a security boundary or an always-on hook.

## Verification
Identify the changed artifact and actual command output. If execution is blocked, name the blocker instead of inventing results.
