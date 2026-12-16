---
name: current-time
description: Use when checking current time in an IANA timezone.
version: 0.1.0
author: Dequanjae, Hermes Agent (adapted from Shayan Rais)
license: MIT
platforms: [linux, macos, windows]
---

# Current Time

## When to Use
Use for an actual current timestamp in an explicit IANA timezone, including Asia/Karachi.

## Prerequisites
Python 3.10+ and system IANA timezone data. The helper does not install missing timezone data.

## Procedure
1. Resolve the user’s intended timezone. Use a known explicit timezone; do not guess an ambiguous location.
2. Resolve `scripts/current_time.py` relative to this skill directory.
3. Call `terminal(command="python <resolved-script-path> Asia/Karachi")`, substituting the requested timezone as a separate safely quoted argument.
4. Return the real timestamp, IANA timezone, and UTC offset. Keep errors explicit.

## Pitfalls
- The upstream example was Pakistan-only. This adaptation does not silently choose Pakistan for every request.
- Never calculate the current time from model memory.

## Verification
Use the helper’s actual JSON response. Unknown timezones must return a nonzero exit status and a clear error.
