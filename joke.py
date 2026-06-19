#!/usr/bin/env python3
import json
import sys
import urllib.error
import urllib.request

API_URL = "https://api.chucknorris.io/jokes/random"


def fetch_joke(url: str = API_URL) -> str:
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "Mozilla/5.0 (compatible; chuck-norris-joke-script/1.0)",
        },
    )
    with urllib.request.urlopen(request, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))
    return data["value"]


def main() -> int:
    try:
        print(fetch_joke())
    except urllib.error.URLError as exc:
        print(f"Failed to fetch joke: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
