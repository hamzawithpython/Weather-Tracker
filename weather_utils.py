
import requests
from weather_module import Weather

API_KEY = "b9bf678417c14bcea80140725230709"
BASE_URL = "http://api.weatherapi.com/v1/current.json"
def fetch_weather(city: str) -> Weather:


    params = {
        "key": API_KEY,
        "q": city,
        "aqi": "no"
    }


    try:
        response = requests.get(BASE_URL, params=params, timeout=5)
        response.raise_for_status()
    except requests.RequestException as e:
        raise RuntimeError(f"Network error while fetching weather for {city}: {e}")


    data = response.json()


    if "error" in data:
        raise ValueError(f"Error from WeatherAPI for city '{city}': {data['error']['message']}")


    current = data["current"]
    location = data["location"]


    return Weather(
        city=location["name"],
        temperature=current["temp_c"],
        condition=current["condition"]["text"],
        humidity=current["humidity"],
        wind_speed=current["wind_kph"],
        last_updated=current["last_updated"]
    )
