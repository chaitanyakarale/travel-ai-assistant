from state.travel_state import TravelState
import requests
from config import WEATHER_API_KEY
# WEATHER TOOL

def get_weather(city):

    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"

        response = requests.get(url, timeout=5)
        data = response.json()

        temp = data["main"]["temp"]
        condition = data["weather"][0]["description"]

        return f"{city} temperature is {temp}°C with {condition}"

    except:
        return "Weather service unavailable."