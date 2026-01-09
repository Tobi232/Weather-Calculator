import pandas as pd
from datetime import datetime
import os

DATA_FILE = "data/weather_log.csv"


def save_weather(data):
    os.makedirs("data", exist_ok=True)

    record = {
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "City": data["city"],
        "Temperature (°C)": data["temperature"],
        "Humidity (%)": data["humidity"],
        "Pressure (hPa)": data["pressure"],
        "Wind Speed (m/s)": data["wind_speed"],
        "Condition": data["description"]
    }

    df = pd.DataFrame([record])

    if os.path.exists(DATA_FILE):
        df.to_csv(DATA_FILE, mode="a", header=False, index=False)
    else:
        df.to_csv(DATA_FILE, index=False)


def load_weather():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    return None
