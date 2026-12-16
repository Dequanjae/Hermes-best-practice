---
name: project-context
description: Use when organizing project instructions and memory.
version: 0.1.0
author: Dequanjae, Hermes Agent (adapted from Shayan Rais)
license: MIT
platforms: [linux, macos, windows]
---

# Project Context

## When to Use
Use when creating or pruning project instructions, especially in a monorepo.

## Procedure
1. Read existing context files before editing. Check the official context-files documentation for precedence.
2. Keep shared architecture, setup, test commands, and sharp edges in root `AGENTS.md`.
3. Put component-specific constraints in nested `AGENTS.md` files instead of repeating the root.
4. Use `AGENTS.override.md` only for an intentional personal replacement. Gitignore personal overrides.
5. Keep agent identity in `HERMES_HOME/SOUL.md`; keep stable user facts separate from task procedures.
6. Use `patch` for narrow edits. Preserve project facts and remove obsolete or duplicated instructions.

## Pitfalls
- Hermes context discovery is not Claude’s filesystem-root traversal. Do not infer loading behavior from filenames alone.
- Different context types have precedence; do not promise they all load together.
- Never place secrets or machine-specific personal paths in shared instructions.

## Verification
Read the final edited context and identify what was removed or moved. Do not claim runtime loading unless observed.

## Sources
https://hermesagent.com/docs/user-guide/features/context-files
