---
name: weather-report
description: Use when fetching current temperature by coordinates.
version: 0.1.0
author: Dequanjae, Hermes Agent (adapted from Shayan Rais)
license: MIT
platforms: [linux, macos, windows]
---

# Weather Report

## When to Use
Use to fetch current temperature from Open-Meteo for known latitude and longitude.

## Prerequisites
Python 3.10+ and HTTPS access to api.open-meteo.com. No API key is required for this example endpoint.

## Procedure
1. Obtain the intended location and known coordinates. Do not substitute Dubai for an unspecified location.
2. Resolve `scripts/weather.py` relative to this skill directory.
3. Call `terminal(command="python <resolved-script-path> 25.2048 55.2708 --unit celsius")` with the actual numeric coordinates and requested unit.
4. Return temperature, returned unit, data time, requested coordinates, and source URL from the real JSON response.
5. If a later artifact is requested, pass the returned data explicitly. Do not change the value or pretend a sample is live.

## Pitfalls
- Dubai coordinates are an example, not the default. Only Celsius and Fahrenheit are accepted.
- API current data is not a promise of a local station measurement. Identify the provider and timestamp.
- A failed request is not permission to invent data. SVG generation is not included in this helper.

## Verification
Inspect the response from a real call before claiming live weather. Offline tests establish parsing and validation only.

## Sources
https://open-meteo.com/en/docs
