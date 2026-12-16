---
name: skill-authoring
description: Use when writing portable Hermes skills.
version: 0.1.0
author: Dequanjae, Hermes Agent (adapted from Shayan Rais)
license: MIT
platforms: [linux, macos, windows]
---

# Skill Authoring

## When to Use
Use to create or adapt an actionable Hermes skill. Do not duplicate a skill that already covers the task.

## Procedure
1. Search the current skill catalog and read any relevant skill before authoring.
2. Write YAML frontmatter with a unique name, a short trigger description, version, license, author, and accurate platforms.
3. Include When to Use, Procedure, Pitfalls, and Verification sections. Use actual Hermes tool names.
4. Put optional material in `references/` and non-trivial helpers in `scripts/`; add one small runnable regression check.
5. Remove foreign execution fields unless their Hermes semantics are documented. Explain any unsupported behavior.
6. Use `skill_manage` for personal skills. For tracked repository skills, use `write_file` or `patch` and commit the intended files.
7. For plugin distribution, register the SKILL.md path with `ctx.register_skill`; do not copy over user skills.

## Pitfalls
- A frontmatter permission string is not a sandbox.
- `context: fork`, Claude model aliases, and shell interpolation are not a portable execution contract.
- Descriptions are frequently loaded; keep detail in the body rather than bloating the catalog.

## Verification
Check frontmatter, referenced files, executable examples, and actual plugin registration when applicable.

## Sources
https://hermesagent.com/docs/user-guide/features/skills
https://hermesagent.com/docs/developer-guide/plugins
