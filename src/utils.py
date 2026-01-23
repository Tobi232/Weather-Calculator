import pandas as pd
from datetime import datetime
import os
import json

DATA_FILE = "data/weather_log.csv"
HISTORY_FILE = "data/location_history.json"


def save_weather(data):
    """Save weather data to CSV log file."""
    os.makedirs("data", exist_ok=True)

    record = {
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "City": data["city"],
        "Country": data.get("country", ""),
        "Temperature (°C)": data["temperature"],
        "Feels Like (°C)": data.get("feels_like", data["temperature"]),
        "Humidity (%)": data["humidity"],
        "Pressure (hPa)": data["pressure"],
        "Wind Speed (m/s)": data["wind_speed"],
        "Cloud Coverage (%)": data.get("cloud_coverage", 0),
        "Condition": data["description"]
    }

    df = pd.DataFrame([record])

    if os.path.exists(DATA_FILE):
        df.to_csv(DATA_FILE, mode="a", header=False, index=False)
    else:
        df.to_csv(DATA_FILE, index=False)


def load_weather():
    """Load weather history from CSV."""
    if os.path.exists(DATA_FILE):
        try:
            return pd.read_csv(DATA_FILE)
        except Exception as e:
            # If CSV is corrupted or has wrong format, return None
            return None
    return None


def save_location_history(city):
    """Save city to location history."""
    os.makedirs("data", exist_ok=True)
    
    history = load_location_history()
    
    # Add city if not already in history
    if city not in history:
        history.insert(0, city)
    else:
        # Move to front (most recent)
        history.remove(city)
        history.insert(0, city)
    
    # Keep only last 20 locations
    history = history[:20]
    
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=2)


def load_location_history():
    """Load search history of locations."""
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r") as f:
                return json.load(f)
        except:
            return []
    return []


def get_weather_stats(city=None):
    """Get statistics for a specific city or all data."""
    df = load_weather()
    if df is None or df.empty:
        return None
    
    if city:
        df = df[df["City"].str.lower() == city.lower()]
    
    if df.empty:
        return None
    
    stats = {
        "avg_temp": df["Temperature (°C)"].mean(),
        "max_temp": df["Temperature (°C)"].max(),
        "min_temp": df["Temperature (°C)"].min(),
        "avg_humidity": df["Humidity (%)"].mean(),
        "avg_wind": df["Wind Speed (m/s)"].mean(),
        "avg_pressure": df["Pressure (hPa)"].mean(),
        "total_records": len(df)
    }
    
    return stats


def get_city_history():
    """Get list of cities by frequency."""
    df = load_weather()
    if df is None or df.empty:
        return {}
    
    city_counts = df["City"].value_counts().to_dict()
    return city_counts
