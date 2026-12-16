---
name: browser-workflow
description: Use when automating websites with existing browser tools.
version: 0.1.0
author: Dequanjae, Hermes Agent (adapted from Shayan Rais)
license: MIT
platforms: [linux, macos, windows]
---

# Browser Workflow

## When to Use
Use for JavaScript pages, forms, interaction, or browser-based UI checks. Use a text fetch for a static page when sufficient.

## Procedure
1. Discover the available browser tools and read their schemas. Reuse the host browser rather than installing agent-browser by default.
2. Navigate and inspect page text, accessibility state, or DOM before acting. Use observed selectors or element references.
3. Fill or click the intended control. Refresh page state after navigation or a material DOM change; stale references are not reliable.
4. Use the host’s secure credential mechanism for login and payment fields. Never request passwords or verification codes in chat.
5. Read back the exact target after an authorized external write. Tool success alone is not proof of the requested effect.
6. Capture and inspect a screenshot when reporting appearance. Preserve useful evidence without leaking session tokens or personal data.

## Pitfalls
- Do not type a password from a source example or save unprotected authentication state as a convenience.
- A login wall is not permission to guess credentials or bypass access controls.
- Form submission, purchase, and publication still require appropriate authorization.

## Verification
Report observed page state and the exact check performed. DOM inspection alone does not establish visual correctness.
