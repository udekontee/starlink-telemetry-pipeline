import unittest
from transform import clean_telemetry

class TestSpaceXData(unittest.TestCase):
    def test_sensor_spike_handling(self):
        """Checks if the 9999.99 spike is caught."""
        sample = {"metadata": {"satellite_id": "TEST"},
                  "telemetry": {"temp_c": 9999.99, "alt_km": 550, "timestamp": "2026-01-01"}}
        result = clean_telemetry(sample)
        self.assertEqual(result["temp"], 85.0)

    def test_altitude_string_cleanup(self):
        """Checks if '550.5 km' becomes a float."""
        sample = {"metadata": {"satellite_id": "TEST"},
                  "telemetry": {"temp_c": 25, "alt_km": "550.5 km", "timestamp": "2026-01-01"}}
        result = clean_telemetry(sample)
        self.assertEqual(result["altitude"], 550.5)

if __name__ == "__main__":
    unittest.main()