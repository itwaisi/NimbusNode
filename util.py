import requests

class WeatherData:
    def __init__(self, json_data):
        self.EpochTime = json_data.get("EpochTime")
        self.Temperature = json_data.get("Temperature")
        self.RelativeHumidity = json_data.get("RelativeHumidity")
        self.Pressure = json_data.get("Pressure")
    
    @staticmethod
    def fetch_weather_data(api_key, location_key):
        url = f"http://dataservice.accuweather.com/currentconditions/v1/{location_key}?apikey={api_key}&details=true"
        response = requests.get(url)
        if response.status_code == 200:
            return WeatherData(response.json()[0])
        else:
            response.raise_for_status()
