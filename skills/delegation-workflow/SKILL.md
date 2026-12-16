---
name: delegation-workflow
description: Use when splitting independent agent work.
version: 0.1.0
author: Dequanjae, Hermes Agent (adapted from Shayan Rais)
license: MIT
platforms: [linux, macos, windows]
---

# Delegation Workflow

## When to Use
Use for independent reasoning-heavy work that benefits from separate context. Do not delegate a single lookup or a trivial mechanical loop.

## Procedure
1. Keep one parent responsible for integration and user communication.
2. Give each `delegate_task` child a bounded goal, full context, exact paths, constraints, and expected output format.
3. Assign disjoint write scope, or use supported workspace isolation before parallel code changes.
4. Batch independent children in one call. Do parent work while children run; respect the tool’s completion-delivery contract.
5. Do not poll transcripts or artifact files for background child completion. End the turn if only child-dependent work remains.
6. Review returned artifacts and claims. Run the relevant check after integration and read back external writes before claiming success.

## Pitfalls
- Children do not inherit every detail of the parent conversation. Explicit context beats implied memory.
- A child cannot resolve a user decision; keep interaction with the parent.
- Do not use an ephemeral child for a job that must survive session termination.
- Do not copy Claude agent-file model, tool, or permission fields into a Hermes request.

## Verification
Account for each assigned result and its integration evidence. Mark unfinished slices as blocked rather than calling the whole task complete.

## Sources
https://hermesagent.com/docs/user-guide/features/delegation
