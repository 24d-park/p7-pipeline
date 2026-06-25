"""
fetch.py - get the 7-day weather forecast for Berkeley from Open-Meteo
and save the raw response to data.json.

Open-Meteo is free and needs no API key.
Run it with:  python3 fetch.py
"""

import json
import urllib.request

# Berkeley, CA coordinates
LATITUDE = 37.8716
LONGITUDE = -122.2727

# Build the API URL.
# - daily=...        which daily values we want (high and low temperature)
# - forecast_days=7  give us the next 7 days
# - timezone=auto    use Berkeley's local time so the dates line up
URL = (
    "https://api.open-meteo.com/v1/forecast"
    f"?latitude={LATITUDE}"
    f"&longitude={LONGITUDE}"
    "&daily=temperature_2m_max,temperature_2m_min"
    "&forecast_days=7"
    "&timezone=auto"
)


def main():
    print("Calling Open-Meteo...")
    # Open the URL and read the response (it comes back as raw bytes).
    with urllib.request.urlopen(URL) as response:
        raw_bytes = response.read()

    # Turn the bytes into text, then parse the JSON into a Python dict.
    data = json.loads(raw_bytes)

    # Save the whole thing to data.json, nicely indented so it's readable.
    with open("data.json", "w") as f:
        json.dump(data, f, indent=2)

    print("Saved the forecast to data.json")


if __name__ == "__main__":
    main()
