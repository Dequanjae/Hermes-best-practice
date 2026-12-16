# Conversion scope

This is a selective native adaptation. It is not a bulk rename or a promise of feature parity.

## Converted

- Project memory: project `AGENTS.md`, nested component guidance, personal overrides, and separate global identity.
- Skills: Hermes frontmatter, tool names, namespaced plugin registration, and individual installation.
- Commands: reusable procedures become skills. No assumption that `.claude/commands/` is a Hermes command registry.
- Subagents: bounded `delegate_task` work with explicit context and parent-owned integration.
- Orchestration: acquire real data, pass explicit results, then produce optional artifacts. No agent for a single HTTP request.
- Browser example: snapshot/action/refresh discipline, using the host’s existing browser tools.
- Pakistan time: a real Python helper supporting any installed IANA timezone, including Asia/Karachi.
- Dubai weather: a real Python helper supporting coordinates and Celsius/Fahrenheit with a request timeout.
- Settings, MCP, hooks, plugins, and startup practices: native guidance in best-practices.md rather than copied foreign schemas.

## Deliberately not copied

- Claude model aliases, effort fields, permission bypasses, team protocols, tool allowlists, and settings.json fields.
  These are not portable security controls. Do not treat prose as a sandbox.
- Claude shell interpolation, `context: fork`, or agent-file frontmatter as executable Hermes features.
- agent-browser CLI and saved-password examples. Existing browser tools and secure credential handling are preferred.
- Presentation-maintenance skills: these refer to the upstream repository’s own slide IDs, CSS classes,
  journey bar, and narrative. They are not general-purpose Hermes capabilities.
- Time/weather SVG creators and presentation assets: no unneeded renderer or asset bundle is installed.
  Rendering remains optional work, not a claimed capability demonstrated by this package.
- Upstream marketplace lists, social claims, status bars, mascots, promotional assets, and external workflow repositories.
- Automatic enforcement hooks. This plugin provides guidance, not a replacement for approval policies or tests.

Existing user skills and settings are outside this conversion’s scope.
