"""Fetch current Open-Meteo temperature for explicit coordinates."""
import argparse
import json
import math
import sys
from urllib.parse import urlencode
from urllib.request import urlopen


BASE_URL = "https://api.open-meteo.com/v1/forecast"


def weather_url(latitude, longitude, unit):
    if not math.isfinite(latitude) or not -90 <= latitude <= 90:
        raise ValueError("latitude must be finite and between -90 and 90")
    if not math.isfinite(longitude) or not -180 <= longitude <= 180:
        raise ValueError("longitude must be finite and between -180 and 180")
    if unit not in ("celsius", "fahrenheit"):
        raise ValueError("unit must be celsius or fahrenheit")
    return BASE_URL + "?" + urlencode({"latitude": latitude, "longitude": longitude,
        "current": "temperature_2m", "temperature_unit": unit, "timezone": "UTC"})


def parse_weather(payload, latitude, longitude, unit, source):
    if payload.get("error"):
        raise ValueError("Open-Meteo: " + str(payload.get("reason", "request rejected")))
    current = payload["current"]
    value = current["temperature_2m"]
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError("API returned no finite numeric temperature")
    returned_unit = payload["current_units"]["temperature_2m"]
    if returned_unit != {"celsius": "°C", "fahrenheit": "°F"}[unit]:
        raise ValueError("API returned an unexpected temperature unit")
    timestamp = current["time"]
    if not isinstance(timestamp, str) or not timestamp:
        raise ValueError("API returned no data timestamp")
    return {"latitude": latitude, "longitude": longitude, "temperature": value,
            "unit": returned_unit, "time": timestamp, "timezone": "UTC",
            "provider": "Open-Meteo", "source": source}


def fetch_weather(latitude, longitude, unit="celsius"):
    source = weather_url(latitude, longitude, unit)
    with urlopen(source, timeout=20) as response:
        payload = json.load(response)
    return parse_weather(payload, latitude, longitude, unit, source)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("latitude", type=float)
    parser.add_argument("longitude", type=float)
    parser.add_argument("--unit", choices=("celsius", "fahrenheit"), default="celsius")
    args = parser.parse_args()
    try:
        print(json.dumps(fetch_weather(args.latitude, args.longitude, args.unit), ensure_ascii=False))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
