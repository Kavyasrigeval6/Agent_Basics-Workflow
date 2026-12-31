import requests
import os
from dotenv import load_dotenv
load_dotenv()
api_key=os.getenv("Weather_api")
geo_url="http://api.openweathermap.org/geo/1.0/direct"
weather_url="https://api.openweathermap.org/data/2.5/weather"
def get_weather(city):
  try:
    response=requests.get(geo_url,params={"q":city,"appid":api_key})
    response.raise_for_status()
    data=response.json()
    if not data:
        return {"error":"location not found"}
    lat=data[0]["lat"]
    lon=data[0]["lon"]
    #print(lat," ",lon)
    url=f"{weather_url}?lat={lat}&lon={lon}&appid={api_key}"
    response=requests.get(url)#here only city is sent as parameter.we can send specific time also
    response.raise_for_status()
    #print(response.status_code)
    #print(response.json())
    return response.json()
  except requests.exceptions.RequestException as e:
    return {"error":e}
    
