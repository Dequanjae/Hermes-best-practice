"""Print the real current time for an explicit IANA timezone."""
import argparse
from datetime import datetime
import json
import sys
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def current_time(timezone):
    now = datetime.now(ZoneInfo(timezone))
    return {"timezone": timezone, "timestamp": now.isoformat(timespec="seconds"),
            "abbreviation": now.tzname()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("timezone", help="IANA timezone, e.g. Asia/Karachi")
    args = parser.parse_args()
    try:
        print(json.dumps(current_time(args.timezone)))
        return 0
    except (ZoneInfoNotFoundError, ValueError) as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
