import requests
import json
def get_country(city_name):
    try:
        city = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json", timeout=5)
        if city.status_code == 200:
            if "results" in city.json():
                return city.json()["results"][0]["country"]
            else:
                return None
        else:
            return None
    except (requests.exceptions.ConnectionError,
            requests.exceptions.Timeout):
        return None
def get_city(city_name):
    try:
        city = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json", timeout=5)
        if city.status_code == 200:
            if "results" in city.json():
                return city.json()["results"][0]["name"]
            else:
                return None
        else:
            return None
    except (requests.exceptions.ConnectionError,
            requests.exceptions.Timeout):
        return None
def get_cords(city_name):
    try:
        city = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json", timeout=5)
        if city.status_code == 200:
            if "results" in city.json():
                lat = city.json()["results"][0]["latitude"]
                lon = city.json()["results"][0]["longitude"]
                return lat,lon
            else:
                return None
        else:
            return None
    except (requests.exceptions.ConnectionError,
            requests.exceptions.Timeout):
        return None
def get_temperature(cords):
    try:
        if cords is None:
            return None
        lat = cords[0]
        lon = cords[1]
        weather = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&timezone=auto", timeout=5)
        if weather.status_code == 200:
            temperature = str(weather.json()["current_weather"]["temperature"]) + str(weather.json()["current_weather_units"]["temperature"])
            return temperature
    except (requests.exceptions.ConnectionError,
            requests.exceptions.Timeout):
        return None
def get_wind_speed(cords):
    try:
        if cords is None:
            return None
        lat = cords[0]
        lon = cords[1]
        weather = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&timezone=auto",timeout=5)
        if weather.status_code == 200:
            wind_speed = str(weather.json()["current_weather"]["windspeed"]) + str(weather.json()["current_weather_units"]["windspeed"])
            return wind_speed
    except (requests.exceptions.ConnectionError,
            requests.exceptions.Timeout):
        return None