import numpy as np
from routing.models import FuelStation
from routing.services.geocoding import geocode_place
from routing.services.routing_client import get_route
from routing.services.geometry import resample_route, stations_near_route
from routing.services.optimizer import cheapest_fuel_stops
def plan_route(start_text,finish_text,corridor_miles=2.0,max_range_miles=500,mpg=10):
    start=geocode_place(start_text)
    if start is None:
        raise ValueError(f"Could not find location:{start_text}")
    finish=geocode_place(finish_text)
    if finish is None:
        raise ValueError(f"Could not find location:{finish_text}")
    start_lat,start_lon,start_display=start
    finish_lat,finish_lon,finish_display=finish
    route=get_route(start_lat,start_lon,finish_lat,finish_lon)
    sample_miles,sample_lats,sample_lons=resample_route(route["cumulative_miles"],route["lats"],route["lons"])
    geocoded=FuelStation.objects.exclude(latitude=None)
    station_lats=np.array([s.latitude for s in geocoded])
    station_lons=np.array([s.longitude for s in geocoded])
    station_list=list(geocoded)
    idx, miles, offsets = stations_near_route(station_lats,station_lons,sample_miles,sample_lats,sample_lons,corridor_miles)
    candidates=[
        {
            "station_id":station_list[i].id,
            "name":station_list[i].name,
            "address":station_list[i].address,
            "city":station_list[i].city,
            "state":station_list[i].state,
            "latitude":station_list[i].latitude,
            "longitude":station_list[i].longitude,
            "price_per_gallon":float(station_list[i].retail_price),
            "distance_from_start_miles":float(m),
        }
        for i,m in zip(idx, miles)
    ]
    candidates.sort(key=lambda c: c["distance_from_start_miles"])
    stops,total_cost=cheapest_fuel_stops(route["distance_miles"],candidates,max_range_miles=max_range_miles,mpg=mpg)

    return {
        "start":{"query":start_text,"resolved":start_display,"lat":start_lat,"lon":start_lon},
        "finish":{"query":finish_text,"resolved":finish_display,"lat":finish_lat,"lon":finish_lon},
        "distance_miles":round(route["distance_miles"],1),
        "duration_hours":round(route["duration_hours"],2),
        "vehicle":{"max_range_miles":max_range_miles,"mpg":mpg},
        "fuel_stops":stops,
        "total_fuel_cost_usd":round(total_cost,2),
        "route_geometry":{
            "type": "LineString",
            "coordinates":list(zip(route["lons"],route["lats"])),
        },
    }