import requests
import json

response = requests.get("https://api.open-meteo.com/v1/forecast?latitude=50.45&longitude=30.52&current_weather=true")
print(response.status_code)
data = response.json()
with open("ruslan12ruslan14.json", "w") as file:
    json.dump(data, file)
print(data["current_weather"]["temperature"],"C")