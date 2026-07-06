import folium
import googlemaps
from folium import PolyLine

# === Replace this with your Google Maps API key ===
API_KEY = "AIzaSyAnsNRo8KAwyo9whC53EmS0J1PNLF43m8g"

# Initialize Google Maps client
gmaps = googlemaps.Client(key=API_KEY)

# Simulate live user location (Tiruppur)
source_name = "Tiruppur, Tamil Nadu"
source_geocode = gmaps.geocode(source_name)[0]['geometry']['location']
source = (source_geocode['lat'], source_geocode['lng'])

# === Step 1: Ask user to enter destination ===
destination_name = input("Enter your destination location: ")

# Get destination coordinates using Google Geocoding API
dest_geocode = gmaps.geocode(destination_name)
if not dest_geocode:
    print("❌ Destination not found. Try again.")
    exit()

destination = (dest_geocode[0]['geometry']['location']['lat'],
               dest_geocode[0]['geometry']['location']['lng'])

print(f"🧭 Route from {source_name} → {destination_name}")

# === Step 2: Get directions from Google Maps API ===
directions = gmaps.directions(source, destination, mode="driving")

# Extract polyline coordinates
route_points = []
for step in directions[0]['legs'][0]['steps']:
    start_loc = step['start_location']
    route_points.append((start_loc['lat'], start_loc['lng']))
route_points.append(destination)

# === Step 3: Create and show Folium map ===
m = folium.Map(location=source, zoom_start=10)

# Add markers
folium.Marker(source, tooltip="Your Location", icon=folium.Icon(color='green')).add_to(m)
folium.Marker(destination, tooltip=destination_name, icon=folium.Icon(color='red')).add_to(m)

# Draw route
folium.PolyLine(route_points, color="blue", weight=5, opacity=0.8).add_to(m)

# Save output
m.save("user_route_map.html")
print("✅ Route map created successfully! Open 'user_route_map.html' to view it.")
