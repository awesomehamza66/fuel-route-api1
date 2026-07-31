import itertools
import requests
OSRM_URL = "http://router.project-osrm.org/route/v1/driving"
def get_route(start_lat,start_lon,end_lat,end_lon):
    coords=f"{start_lon},{start_lat};{end_lon},{end_lat}"
    url=f"{OSRM_URL}/{coords}"
    params={"overview":"full","geometries":"geojson","annotations":"distance"}
    response=requests.get(url,params=params,timeout=20)
    response.raise_for_status()
    payload=response.json()
    if payload.get("code")!="Ok" or not payload.get("routes"):
        raise ValueError(f"No route found (OSRM code:{payload.get('code')})")
    route=payload["routes"][0]
    coordinates=route["geometry"]["coordinates"]
    lons=[c[0] for c in coordinates]
    lats=[c[1] for c in coordinates]
    segment_meters=route["legs"][0]["annotation"]["distance"]
    cumulative_meters=list(itertools.accumulate(segment_meters,initial=0))
    cumulative_miles=[m/1609.344 for m in cumulative_meters]
    n=min(len(lats),len(cumulative_miles))
    return {
        "distance_miles":route["distance"]/1609.344,
        "duration_hours":route["duration"]/3600,
        "lats":lats[:n],
        "lons":lons[:n],
        "cumulative_miles":cumulative_miles[:n],
    }