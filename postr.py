#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "requests>=2.34.2",
# ]
# ///
import requests

def main() -> None:
    url = input("webhook url: ")
    while True:
        msg = input("enter message: ")
        response = requests.post(url, {'content': msg })
        print(response.status_code)
if __name__ == "__main__":
    main()
