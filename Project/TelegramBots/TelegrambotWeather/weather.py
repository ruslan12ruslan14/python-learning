import requests

def get_city_data(city_name):
    try:
        city = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json", timeout=5)
        if city.status_code == 200:
            if "results" in city.json():
                cords = (city.json()["results"][0]["latitude"], city.json()["results"][0]["longitude"])
                country = city.json()["results"][0]["country"]
                name_city = city.json()["results"][0]["name"]
                return{
                    "name":name_city,
                    "country":country,
                    "cords":cords
                }
            else:
                return None
        else:
            print(1)
            return None
    except (requests.exceptions.ConnectionError,
            requests.exceptions.Timeout):
        return None
def get_weather(cords):
    try:
        if cords is None:
            return None
        lat = cords[0]
        lon = cords[1]
        weather = requests.get(
            f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&timezone=auto",timeout=5)
        if weather.status_code == 200:
            temperature = str(weather.json()["current_weather"]["temperature"]) + str(weather.json()["current_weather_units"]["temperature"])
            wind_speed = str(weather.json()["current_weather"]["windspeed"]) + str(weather.json()["current_weather_units"]["windspeed"])
            code = int(weather.json()["current_weather"]["weathercode"])

            return {
                "temperature":temperature,
                "wind_speed":wind_speed,
                "code":code
            }
        else:
            return None
    except (requests.exceptions.ConnectionError,
            requests.exceptions.Timeout):
        return None