#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///

import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: define <word>")
        return

    word = sys.argv[1]
    encoded_word = urllib.parse.quote(word)
    url = f"https://en.wiktionary.org/api/rest_v1/page/definition/{encoded_word}"

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "define-cli/1.0"}
    )

    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            data = json.load(response)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"No definition found for '{word}'")
        else:
            print(f"HTTP error: {e.code}")
        return
    except urllib.error.URLError as e:
        print(f"Connection error: {e.reason}")
        return

    english = data.get("en")

    if not english:
        print(f"No English definition found for '{word}'")
        return

    for entry in english:
        part_of_speech = entry.get("partOfSpeech", "unknown")
        print(f"\n{part_of_speech}")

        for definition in entry.get("definitions", []):
            text = re.sub(r"<[^>]+>", "", definition.get("definition", ""))
            text = text.strip()

            if text:
                print(f"  • {text}")


if __name__ == "__main__":
    main()
