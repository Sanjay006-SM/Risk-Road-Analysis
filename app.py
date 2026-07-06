from flask import Flask, render_template, request
import pandas as pd
import folium
import os
import requests

app = Flask(__name__)

# Load accident dataset
df = pd.read_csv("accident_data.csv")
df.columns = df.columns.str.strip()

ORS_API_KEY = "8948a3b0967232862a54dcbe4dbc4f84"  # Get free from openrouteservice.org

@app.route('/', methods=['GET', 'POST'])
def index():
    # Default center on Tamil Nadu
    accident_map = folium.Map(location=[11.1271, 78.6569], zoom_start=7)

    # Add accident hotspots
    for _, row in df.iterrows():
        popup_text = (f"<b>Location:</b> {row['Location_Name']}<br>"
                      f"<b>Accidents:</b> {row['Accident_Freq']}<br>"
                      f"<b>Severity:</b> {row['Severity']}<br>"
                      f"<b>Weather:</b> {row['Weather']}<br>"
                      f"<b>Road Type:</b> {row['Road_Type']}<br>"
                      f"<b>Time:</b> {row['Time']}<br>"
                      f"<b>Risk Score:</b> {row['Risk_Score']}<br>"
                      f"<b>Recommendation:</b> {row['Recommendation']}")

        folium.Marker(
            location=[row['Lat'], row['Lon']],
            popup=popup_text,
            tooltip=row['Location_Name'],
            icon=folium.Icon(color="red" if row['Severity'] == "High" else "blue")
        ).add_to(accident_map)

    # If user submits a route request
    if request.method == 'POST':
        start = request.form.get('start')
        dest = request.form.get('dest')

        if start and dest:
            url = f"https://api.openrouteservice.org/v2/directions/driving-car"
            headers = {"Authorization": ORS_API_KEY}
            params = {
                "start": start,   # "lon,lat"
                "end": dest       # "lon,lat"
            }

            response = requests.get(url, headers=headers, params=params)

            if response.status_code == 200:
                coords = response.json()["features"][0]["geometry"]["coordinates"]

                route_points = [(lat, lon) for lon, lat in coords]
                folium.PolyLine(route_points, color="green", weight=5).add_to(accident_map)

                # Add start & destination markers
                folium.Marker(route_points[0], tooltip="Start", icon=folium.Icon(color="green")).add_to(accident_map)
                folium.Marker(route_points[-1], tooltip="Destination", icon=folium.Icon(color="purple")).add_to(accident_map)

    # Save map
    map_path = os.path.join("static", "map.html")
    accident_map.save(map_path)

    return render_template("index.html")

if __name__ == '__main__':
    app.run(debug=True)
