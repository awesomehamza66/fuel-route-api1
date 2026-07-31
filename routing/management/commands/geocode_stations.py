import time
from django.core.management.base import BaseCommand
from routing.models import FuelStation
from routing.services.geocoding import geocode_city_state
class Command(BaseCommand):
    help = "Geocode each unique city/state in FuelStation and apply to matching rows."
    def add_arguments(self,parser):
        parser.add_argument("--limit",type=int,default=None,help="Only geocode the first N city/state pairs (for quick testing).",)
        parser.add_argument("--only-missing",action="store_true",help="Skip city/state pairs that already have coordinates.",)
    def handle(self, *args, **options):
        city_states=(FuelStation.objects.values_list("city", "state").distinct().order_by("city","state"))
        city_states=list(city_states)
        if options["only_missing"]:
            already_done=set(FuelStation.objects.exclude(latitude=None).values_list("city","state").distinct())
            city_states=[cs for cs in city_states if cs not in already_done]
        if options["limit"]:
            city_states=city_states[:options["limit"]]
        total=len(city_states)
        self.stdout.write(f"Geocoding {total} city/state pairs...")
        resolved,failed=0,0
        for i,(city,state) in enumerate(city_states,start=1):
            result = geocode_city_state(city,state)
            if result is None:
                failed+=1
                self.stdout.write(self.style.WARNING(f"No match for {city},{state}"))
            else:
                lat,lon=result
                FuelStation.objects.filter(city=city, state=state).update(latitude=lat, longitude=lon)
                resolved+=1
            if i%25==0 or i==total:
                self.stdout.write(f"  {i}/{total} done ({resolved} resolved, {failed} failed)")
            time.sleep(1)
        self.stdout.write(self.style.SUCCESS(f"Done. {resolved} resolved, {failed} failed."))