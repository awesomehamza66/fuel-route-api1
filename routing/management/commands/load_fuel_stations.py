import csv
from django.core.management.base import BaseCommand
from routing.models import FuelStation
class Command(BaseCommand):
    help="Load the OPIS fuel price CSV into the FuelStation table."
    def add_arguments(self, parser):
        parser.add_argument("--csv-path",default="data/fuel-prices-for-be-assessment.csv",)
    def handle(self, *args, **options):
        csv_path=options["csv_path"]
        self.stdout.write(f"Loading {csv_path} ...")
        FuelStation.objects.all().delete()
        stations=[]
        with open(csv_path,newline="",encoding="utf-8-sig") as f:
            reader=csv.DictReader(f)
            for row in reader:
                stations.append(FuelStation(opis_truckstop_id=int(row["OPIS Truckstop ID"]),
                                name=row["Truckstop Name"].strip(),
                                address=row["Address"].strip(),
                                city=row["City"].strip(),
                                state=row["State"].strip(),
                                rack_id=int(row["Rack ID"]) if row["Rack ID"] else None,
                                retail_price=row["Retail Price"],
                                )
                            )
        FuelStation.objects.bulk_create(stations,batch_size=1000)
        self.stdout.write(self.style.SUCCESS(f"Loaded {len(stations)} stations."))