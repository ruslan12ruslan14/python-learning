import requests

def get_temperature(lat,lon):
    try:
        weather = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&timezone=auto",timeout=10)
        if weather.status_code == 200:
            temperature = weather.json()["current_weather"]["temperature"]
            return temperature
    except requests.exceptions.ConnectionError, requests.exceptions.Timeout:
        return None

if __name__ == "__main__":
    lat = float(input("Enter Latitude: "))
    lon = float(input("Enter Longitude: "))
    print(get_temperature(lat,lon))
