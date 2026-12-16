# Hermes-best-practice

Hermes-native engineering guidance, seven portable skills, and an opt-in skill-bundle plugin.
Adapted from [Shayan Rais’s claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice).
This is an independent adaptation, not an official Nous Research product or a complete port.

## Install as a plugin

```sh
hermes plugins install Dequanjae/Hermes-best-practice --no-enable
hermes plugins enable hermes-best-practice
```

Restart Hermes to load the enabled plugin. Private repositories require Git credentials
available to Hermes; a connected GitHub MCP account alone does not authenticate Git clones.
For a local checkout, follow `hermes plugins install --help` for supported local-source syntax.

The plugin only registers skills through `ctx.register_skill`. It does not install dependencies,
modify existing skills, inject prompts, register hooks, or change configuration during registration.
Skills load with their qualified names, for example:

```python
skill_view(name="hermes-best-practice:engineering-workflow")
skill_view(name="hermes-best-practice:current-time")
```

## Install individual skills instead

```sh
hermes skills inspect Dequanjae/Hermes-best-practice/skills/engineering-workflow
hermes skills install Dequanjae/Hermes-best-practice/skills/engineering-workflow
```

Use either the plugin or individual copies unless you intentionally want duplicates.
No existing local skills are removed or replaced by this repository.

## Skills

- **engineering-workflow** — inspect, scope, implement, and report evidence without ceremony.
- **project-context** — maintain concise project instructions and separate them from personal memory.
- **skill-authoring** — author portable Hermes skills with progressive disclosure.
- **delegation-workflow** — assign bounded independent work and integrate the result.
- **browser-workflow** — automate through available browser tools without adding another browser dependency.
- **current-time** — query an explicit IANA timezone; Pakistan is supported, not hardcoded.
- **weather-report** — retrieve Open-Meteo temperature for validated coordinates; Dubai is an example, not a default.

See [best practices](docs/best-practices.md), [conversion scope](docs/conversion.md),
and [sources and attribution](NOTICE.md).

## Run the examples

Python 3.10+ is required. Timezone examples require system IANA timezone data.

```sh
python skills/current-time/scripts/current_time.py Asia/Karachi
python skills/weather-report/scripts/weather.py 25.2048 55.2708 --unit celsius
python -m unittest discover -s tests -v
hermes plugins doctor . --ci
```

Tests are offline. Weather requires HTTPS access to api.open-meteo.com.
A successful unit test is not proof of live weather availability or visual rendering.
