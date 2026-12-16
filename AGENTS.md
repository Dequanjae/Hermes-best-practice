# Repository instructions

This repository adapts Claude Code practices to Hermes, not Claude configuration syntax.
Keep the plugin a dependency-free skill bundle. Do not introduce automatic hooks, telemetry,
credential access, or config writes. Use documented Hermes APIs and cite upstream sources.

Run `python -m unittest discover -s tests -v` before submitting code changes.
Run `hermes plugins doctor . --ci` when Hermes is available. Record exactly what ran.
Preserve the upstream MIT notice. Keep unconverted features explicit in docs/conversion.md.
