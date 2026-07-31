import numpy as np
EARTH_RADIUS_MILES=3958.8
def haversine_miles(lat1,lon1,lat2,lon2):
    lat1,lon1,lat2,lon2=map(np.radians,(lat1,lon1,lat2,lon2))
    dlat=lat2-lat1
    dlon=lon2-lon1
    a=np.sin(dlat/2)**2+np.cos(lat1)*np.cos(lat2)*np.sin(dlon/2)**2
    return 2*EARTH_RADIUS_MILES*np.arcsin(np.sqrt(a))
def resample_route(cumulative_miles,lats,lons,step_miles=5.0):
    cumulative_miles = np.array(cumulative_miles)
    lats=np.array(lats)
    lons=np.array(lons)
    total_miles=cumulative_miles[-1]
    n_samples=max(int(total_miles/step_miles)+1,2)
    sample_miles=np.linspace(0,total_miles,n_samples)
    sample_lats=np.interp(sample_miles,cumulative_miles,lats)
    sample_lons=np.interp(sample_miles,cumulative_miles,lons)
    return sample_miles,sample_lats,sample_lons
def stations_near_route(station_lats,stations_lons,sample_miles,sample_lats,sample_lons,corridor_miles=2.0):
    station_lats=np.array(station_lats)
    stations_lons=np.array(stations_lons)
    dist_matrix=haversine_miles(station_lats[:,None],stations_lons[:,None],sample_lats[None,:],sample_lons[None,:],)
    nearest_sample_idx=np.argmin(dist_matrix,axis=1)
    nearest_dist=dist_matrix[np.arange(len(station_lats)),nearest_sample_idx]
    on_route=nearest_dist<=corridor_miles
    matched_indices=np.nonzero(on_route)[0]
    return (matched_indices,sample_miles[nearest_sample_idx[on_route]],nearest_dist[on_route],)
