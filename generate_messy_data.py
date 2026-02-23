import json
import random
from datetime import datetime, timedelta
from faker import Faker

fake = Faker()


def generate_messy_telemetry(satellite_id):
    dt = datetime.utcnow() - timedelta(minutes=random.randint(0, 1000))
    ts = dt.isoformat() if random.random() > 0.1 else dt.strftime("%d/%m/%Y %H:%M:%S")
    temp = 9999.99 if random.random() > 0.98 else round(random.uniform(-50.0, 100.0), 2)
    battery = round(random.uniform(11.5, 15.0), 2) if random.random() > 0.15 else None
    altitude = str(round(random.uniform(540.0, 560.0), 2)) + " km" if random.random() > 0.9 else round(
        random.uniform(540.0, 560.0), 2)

    return {
        "metadata": {"satellite_id": satellite_id},
        "telemetry": {"timestamp": ts, "temp_c": temp, "battery_v": battery, "alt_km": altitude}
    }


if __name__ == "__main__":
    satellite_ids = [f"STARLINK-{i}" for i in range(100, 110)]
    data = [generate_messy_telemetry(random.choice(satellite_ids)) for _ in range(10000)]

    with open("raw_telemetry.json", "w") as f:
        json.dump(data, f, indent=4)
    print("🚀 Success! Generated 10,000 rows of messy telemetry in raw_telemetry.json")