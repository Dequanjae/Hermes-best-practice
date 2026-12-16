"""Small offline checks; these do not claim live API or renderer coverage."""
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class BundleTests(unittest.TestCase):
    def test_plugin_registration_and_skill_format(self):
        plugin = load("bundle", ROOT / "__init__.py")
        registered = {}
        class Context:
            def register_skill(self, name, path):
                if name in registered:
                    raise AssertionError("duplicate skill")
                registered[name] = path
        plugin.register(Context())
        expected = {"engineering-workflow", "project-context", "skill-authoring",
                    "delegation-workflow", "browser-workflow", "current-time", "weather-report"}
        self.assertEqual(set(registered), expected)
        for name, path in registered.items():
            text = path.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"))
            frontmatter, body = text[4:].split("\n---\n", 1)
            self.assertIn("name: " + name, frontmatter.splitlines())
            description = re.search(r"^description: (.+)$", frontmatter, re.M).group(1)
            self.assertLessEqual(len(description), 60)
            for section in ("## When to Use", "## Procedure", "## Pitfalls", "## Verification"):
                self.assertIn(section, body)

    def test_time(self):
        script = ROOT / "skills/current-time/scripts/current_time.py"
        module = load("clock", script)
        self.assertTrue(module.current_time("Asia/Karachi")["timestamp"].endswith("+05:00"))
        result = subprocess.run([sys.executable, str(script), "Not/AZone"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("error", json.loads(result.stderr))

    def test_weather_validation_and_parser(self):
        weather = load("weather", ROOT / "skills/weather-report/scripts/weather.py")
        query = parse_qs(urlsplit(weather.weather_url(25.2048, 55.2708, "fahrenheit")).query)
        self.assertEqual(query["temperature_unit"], ["fahrenheit"])
        for latitude, longitude, unit in ((91, 0, "celsius"), (0, 181, "celsius"),
                (float("nan"), 0, "celsius"), (0, float("inf"), "celsius"), (0, 0, "kelvin")):
            with self.assertRaises(ValueError):
                weather.weather_url(latitude, longitude, unit)
        payload = {"current": {"temperature_2m": 20, "time": "2026-01-01T00:00"},
                   "current_units": {"temperature_2m": "°C"}}
        result = weather.parse_weather(payload, 0, 0, "celsius", "test-fixture")
        self.assertEqual(result["temperature"], 20)
        for value in (None, True, float("nan"), "20"):
            payload["current"]["temperature_2m"] = value
            with self.assertRaises(ValueError):
                weather.parse_weather(payload, 0, 0, "celsius", "test-fixture")
        with self.assertRaises(ValueError):
            weather.parse_weather({"error": True, "reason": "bad request"}, 0, 0, "celsius", "test-fixture")


if __name__ == "__main__":
    unittest.main()
