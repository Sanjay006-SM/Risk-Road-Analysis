import phonenumbers
import opencage
import folium
from my_phone import number

from phonenumbers import geocoder

pepnumber = phonenumbers.parse(number)
location = geocoder.description_for_number(pepnumber, "en")
print(location)

from phonenumbers import carrier
service_pro = phonenumbers.parse(number)
print(carrier.name_for_number(service_pro,"en"))

from opencage.geocoder import OpenCageGeocode

key = 'd2db4d638d2c440f924ce8fc3dd4ddbb'
geocoder = OpenCageGeocode(key)
qery= str(location)
results = geocoder.geocode(qery)
#print(results)


lat = results[0]['geometry']['lat']
lng = results[0]['geometry']['lng']

print(lat,lng)
myMap= folium.Map(location=[lat,lng],zoom_start=9)
folium.Marker([lat,lng], popup=location).add_to(myMap)
myMap.save("mylocation.html")