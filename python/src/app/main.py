import os
from sqlalchemy.orm import sessionmaker
from python.src.app.util import WeatherData
import json
import datetime
import schedule
import time
import python.src.app.models as models
from dotenv import load_dotenv

load_dotenv()

ACCU_API_KEY = os.environ["ACCU_API_KEY"]

with open('config.json', 'r') as f:
    config = json.load(f)

Session = sessionmaker(bind=models.engine)
session = Session()

def weather():
    api_key = ACCU_API_KEY

    for keys in config['locations']:
        location_key = keys['location_key']
        weather_data = WeatherData.fetch_weather_data(api_key, location_key)

        time_source_checked = datetime.datetime.fromtimestamp(weather_data.EpochTime)
        location = keys['location']
        location_key = keys['location_key']
        zip = keys['zip']
        temp = str(weather_data.Temperature['Metric']['Value'])+'C'
        humidity = str(weather_data.RelativeHumidity)+'%'
        pressure = str(weather_data.Pressure['Metric']['Value'])+'mb'

        data = models.WeatherInfo(time_source_checked=time_source_checked, location=location, location_key=location_key, zip=zip, temp=temp, humidity=humidity, pressure=pressure)
        session.add(data)
        session.commit()

        print(f'[NimbusNode] :: Added data :: {data.zip} @ {data.time_ran}')

        session.close()

weather()

schedule.every(1).hour.do(weather)

if __name__ == "__main__":

    print('[NimbusNode] :: Running...')

    while True:
        schedule.run_pending()
        time.sleep(1)