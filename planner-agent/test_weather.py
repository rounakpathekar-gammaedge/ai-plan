from tools.weather import get_weather

cities = ["Indore", "Mumbai", "Delhi", "Pune"]

for city in cities:
    print(city, ":", get_weather(city))
