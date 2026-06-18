from geopy.geocoders import Nominatim
from geopy.adapters import RequestsAdapter

geolocator = Nominatim(
    user_agent="WeatherDisplay",
    adapter_factory=RequestsAdapter
)

location = geolocator.geocode("Oklahoma City, OK")

print(location.latitude)
print(location.longitude)