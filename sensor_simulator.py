"""Generate simulated readings for one vertical farming capsule."""
import random


def get_sensor_reading():
    """Return plausible demo values, not readings from physical sensors."""
    return {
        "temperature_c": round(random.uniform(17, 31), 1),
        "humidity_pct": round(random.uniform(40, 85), 1),
        "light_lux": int(random.uniform(5000, 21000)),
        "mist_level": round(random.uniform(15, 85), 1),
    }


if __name__ == "__main__":
    print("SIMULATED capsule reading (not real sensor data):")
    for key, value in get_sensor_reading().items():
        print(f"{key}: {value}")
