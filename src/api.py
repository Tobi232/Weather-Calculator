import requests
from datetime import datetime

API_KEY = "dbffc766780a2f47a0fd6ffe8da04bac"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"


def fetch_weather(city):
    """Fetch current weather data from OpenWeatherMap API."""
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)

        if response.status_code != 200:
            raise ValueError("City not found or API error")

        data = response.json()

        weather_data = {
            "city": data["name"],
            "country": data["sys"].get("country", ""),
            "temperature": round(data["main"]["temp"], 1),
            "feels_like": round(data["main"]["feels_like"], 1),
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "wind_speed": round(data["wind"]["speed"], 1),
            "wind_gust": round(data["wind"].get("gust", 0), 1),
            "description": data["weather"][0]["description"].title(),
            "icon": data["weather"][0]["icon"],
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "sunrise": datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%H:%M"),
            "sunset": datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%H:%M"),
            "visibility": round(data.get("visibility", 0) / 1000, 2),
            "cloud_coverage": data.get("clouds", {}).get("all", 0),
            "latitude": data["coord"]["lat"],
            "longitude": data["coord"]["lon"]
        }
        
        return weather_data
    
    except requests.exceptions.RequestException as e:
        raise ValueError(f"Network error: {str(e)}")
    except KeyError:
        raise ValueError("Invalid API response")


def get_forecast(city):
    """Fetch 5-day weather forecast."""
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    
    try:
        response = requests.get(FORECAST_URL, params=params, timeout=10)
        
        if response.status_code != 200:
            raise ValueError("Cannot fetch forecast")
        
        return response.json()
    
    except requests.exceptions.RequestException as e:
        raise ValueError(f"Network error: {str(e)}")
