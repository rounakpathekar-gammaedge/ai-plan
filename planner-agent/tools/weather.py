WEATHER_DATA = {
    "indore": "Sunny, 28°C",
    "mumbai": "Cloudy, 31°C",
    "delhi": "Foggy, 22°C",
    "bangalore": "Rainy, 24°C",
}


def get_weather(city: str):
    city = city.lower().strip()

    if city in WEATHER_DATA:
        return WEATHER_DATA[city]

    return f"Weather data not available for {city}."
