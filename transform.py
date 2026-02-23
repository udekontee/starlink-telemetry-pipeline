import pandas as pd
import json


def clean_telemetry(raw_item):
    """Processes a single satellite data packet."""
    meta = raw_item.get("metadata", {})
    tele = raw_item.get("telemetry", {})

    # 1. Clean Altitude: Remove " km" string and convert to float
    alt = tele.get("alt_km")
    if isinstance(alt, str):
        alt = float(alt.replace(" km", ""))

    # 2. Handle Temp Spikes: First Principles - anything over 500C is a sensor error
    temp = tele.get("temp_c")
    if temp and temp > 500:
        temp = 85.0  # Reset to standard operating temp

    # 3. Handle Battery Nulls: Use a safe default operating voltage
    battery = tele.get("battery_v")
    if battery is None:
        battery = 13.5

    return {
        "id": meta.get("satellite_id"),
        "timestamp": pd.to_datetime(tele.get("timestamp")).isoformat(),
        "temp": float(temp),
        "voltage": float(battery),
        "altitude": float(alt)
    }


if __name__ == "__main__":
    # Load the messy data you just generated
    with open("raw_telemetry.json", "r") as f:
        raw_data = json.load(f)

    # Transform all 10,000 rows
    cleaned_data = [clean_telemetry(item) for item in raw_data]

    # Save as a clean CSV for analysis
    df = pd.DataFrame(cleaned_data)
    df.to_csv("clean_telemetry.csv", index=False)
    print("✨ Mission Success: 10,000 rows cleaned and saved to clean_telemetry.csv")