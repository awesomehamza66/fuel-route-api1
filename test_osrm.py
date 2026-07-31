import requests

def get_route(start_lat, start_lon, end_lat, end_lon):
    coords = f"{start_lon},{start_lat};{end_lon},{end_lat}"
    url = f"http://router.project-osrm.org/route/v1/driving/{coords}"
    params = {
        "overview": "full",
        "geometries": "geojson",
        "annotations": "distance",
    }
    response = requests.get(url, params=params, timeout=20)
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    data = get_route(41.8781, -87.6298, 39.7392, -104.9903)
    route = data["routes"][0]
    print("Distance (meters):", route["distance"])
    print("Distance (miles):", route["distance"] / 1609.344)
    print("Duration (hours):", route["duration"] / 3600)
    print("Number of geometry points:", len(route["geometry"]["coordinates"]))
    print("Number of distance segments:", len(route["legs"][0]["annotation"]["distance"]))