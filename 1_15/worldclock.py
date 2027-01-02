from datetime import datetime
from zoneinfo import ZoneInfo
from geopy.geocoders import Nominatim
from timezonefinder import TimezoneFinder

geolocator = Nominatim(user_agent="world_clock")
tf = TimezoneFinder()


def get_time(loc):
    try:
        location = geolocator.geocode(loc)

        if not location:
            print("No such location")
            return

        lat = location.latitude
        lon = location.longitude

        timezone_name = tf.timezone_at(
            lat=lat,
            lng=lon
        )

        local_time = datetime.now(ZoneInfo(timezone_name))

        print(f"{location.address}:{local_time}\n")
        
    except Exception as e:
        print(e)

while True:
    loc = input("\nEnter location: ")
    get_time(loc)

