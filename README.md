# Fuel Route API

A Django REST API that plans a route between two US locations, finds the
cheapest fuel stops along the way within a 500-mile vehicle range, and
returns the total fuel cost assuming 10 mpg.

## Setup

```bash
git clone <this-repo-url> fuel-route-api
cd fuel-route-api
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py load_fuel_stations
python manage.py geocode_stations --only-missing
python manage.py runserver
```

Note: `geocode_stations` calls the free Nominatim API (~1 req/sec) to
resolve ~3,900 unique city/state pairs from the price sheet — the full
run takes about an hour. It's safe to Ctrl+C and resume later with the
same command. Use `--limit 50` for a quick test run first.

## Usage

**API:**
```bash
curl -X POST http://127.0.0.1:8000/api/route/ \
  -H "Content-Type: application/json" \
  -d '{"start": "Chicago, IL", "finish": "Denver, CO"}'
```
Returns distance, an ordered list of fuel stops, total fuel cost, and
the route as GeoJSON.

**Visual map (browser):**
```
http://127.0.0.1:8000/api/route/map/?start=Chicago,+IL&finish=Denver,+CO
```

## How it works

- Routing: [OSRM](https://project-osrm.org/), 1 API call per request
- Geocoding start/finish: [Nominatim](https://nominatim.org/), 2 calls per request
- Fuel stations are geocoded once, offline (not per request) since most
  CSV addresses are highway-exit descriptions, not real street addresses
- Fuel stop selection: filters stations near the route, then uses a
  shortest-cost dynamic program to pick the cheapest sequence of stops
  that never exceeds the 500-mile range

## Assumptions

- Vehicle starts full; only fuel purchased along the route is counted,
  so trips under 500 miles cost $0
- At each stop, just enough fuel is bought for the next leg (not a full
  tank) — this is what makes "cheapest" solvable exactly
- A station counts as "on the route" if it's within ~2 miles of the
  driving path