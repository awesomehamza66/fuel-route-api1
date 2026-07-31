import time
import requests
NOMINATIM_URL="https://nominatim.openstreetmap.org/search"
USER_AGENT="fuel-route-api-assessment ([muhammadhamza1210@gamil.com])"
def geocode_city_state(city,state):
    params={"q":f"{city},{state},USA","format":"jsonv2","limit":1,}
    headers={"User-Agent":USER_AGENT}
    response=requests.get(NOMINATIM_URL,params=params,headers=headers,timeout=10)
    response.raise_for_status()
    results=response.json()
    if not results:
        return None
    top=results[0]
    return float(top["lat"]),float(top["lon"])
def geocode_place(query):
    params={"q":query,"format":"jsonv2","limit":1}
    headers={"User-Agent":USER_AGENT}
    response=requests.get(NOMINATIM_URL,params=params,headers=headers,timeout=10)
    response.raise_for_status()
    results=response.json()
    if not results:
        return None
    top=results[0]
    return float(top["lat"]),float(top["lon"]),top["display_name"]