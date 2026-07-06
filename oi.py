import phonenumbers
from phonenumbers import geocoder, carrier
from opencage.geocoder import OpenCageGeocode
import folium
from my_phone import number

# Parse phone number
pepnumber = phonenumbers.parse(number)

# Get general location (e.g., country or region)
location = geocoder.description_for_number(pepnumber, "en")
print("Location:", location)

# Get carrier name
service_provider = carrier.name_for_number(pepnumber, "en")
print("Carrier:", service_provider)

# OpenCage API Key
key = 'd2db4d638d2c440f924ce8fc3dd4ddbb'  # Replace with your actual API key
geocoder_oc = OpenCageGeocode(key)

# Geocode the location name to get lat/lng
query = location
results = geocoder_oc.geocode(query)

if results and len(results):
    lat = results[0]['geometry']['lat']
    lng = results[0]['geometry']['lng']
    print(f"Latitude: {lat}, Longitude: {lng}")

    # Create map
    my_map = folium.Map(location=[lat, lng], zoom_start=6)
    folium.Marker([lat, lng], popup=location).add_to(my_map)

    # Save map to file
    my_map.save("mylocation.html")
    print("Map saved as 'mylocation.html'")
else:
    print("Could not find coordinates for location.")
