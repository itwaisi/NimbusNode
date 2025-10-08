import os
from sqlalchemy import create_engine
from sqlalchemy import Column, String, Integer, DateTime, JSON
from sqlalchemy.orm import sessionmaker, declarative_base
from uuid import uuid4
import datetime
from dotenv import load_dotenv

load_dotenv()

NN_DB_SQLITE_LOCATION = os.environ["NN_DB_SQLITE_LOCATION"]

engine = create_engine(fr'sqlite:///{NN_DB_SQLITE_LOCATION}/weather_data.sqlite', echo=False)

base = declarative_base()

class WeatherInfo(base):
    __tablename__ = 'weatherinfo'

    id = Column(String(150), primary_key=True, default=lambda: str(uuid4()))
    time_source_checked = Column(String(150))
    time_ran = Column(String(150), default=lambda: datetime.datetime.now(tz=datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S'))
    location = Column(String(150))
    location_key = Column(String(150))
    zip = Column(String(150))
    temp = Column(String(150))
    humidity = Column(String(150))
    pressure = Column(String(150))

    def __init__(self, time_source_checked, location, location_key, zip, temp, humidity, pressure):
        self.time_source_checked = time_source_checked
        self.location = location
        self.location_key = location_key
        self.zip = zip
        self.temp = temp
        self.humidity = humidity
        self.pressure = pressure

base.metadata.create_all(engine)