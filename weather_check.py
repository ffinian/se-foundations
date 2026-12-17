import requests

weatherUrl = "https://api.open-meteo.com/v1/forecast"

query_params = {"latitude": 18.7883,
    "longitude": 98.9853,
    "current_weather": True,}


response = requests.get(url = weatherUrl, params = query_params, timeout = 10)


response.raise_for_status()

weatherData = response.json()

weather = weatherData["current_weather"]



print(f"Status:{response.status_code}")
print(f"Temperature:{weather['temperature']}C")
print(f"Wind speed:{weather['windspeed']}")
print(f"Wind direction:{weather['winddirection']} degrees")
