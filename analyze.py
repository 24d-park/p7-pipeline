"""
analyze.py - load the saved forecast from data.json and make a line chart
of the daily high and low temperatures, saved as trend.png.

Run it with:  python3 analyze.py
(Make sure you've run fetch.py first so data.json exists.)
"""

import json

import matplotlib.pyplot as plt


def main():
    # Load the data we saved earlier.
    with open("data.json") as f:
        data = json.load(f)

    # The interesting numbers live under the "daily" key.
    daily = data["daily"]
    dates = daily["time"]                      # list of date strings
    highs = daily["temperature_2m_max"]        # list of daily high temps
    lows = daily["temperature_2m_min"]         # list of daily low temps

    # Figure out the unit (°C or °F) from the API's own labels, just for the axis.
    unit = data["daily_units"]["temperature_2m_max"]

    # --- make the chart ---------------------------------------------------
    plt.figure(figsize=(9, 5))

    # Two lines: one for highs, one for lows.
    plt.plot(dates, highs, marker="o", label="High")
    plt.plot(dates, lows, marker="o", label="Low")

    # Shade the gap between high and low so the daily range is easy to see.
    plt.fill_between(dates, lows, highs, alpha=0.1)

    plt.title("Berkeley - 7 Day Temperature Forecast")
    plt.xlabel("Date")
    plt.ylabel(f"Temperature ({unit})")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)     # tilt the dates so they don't overlap
    plt.tight_layout()          # make sure nothing gets cut off

    plt.savefig("trend.png", dpi=120)
    print("Saved the chart to trend.png")


if __name__ == "__main__":
    main()
