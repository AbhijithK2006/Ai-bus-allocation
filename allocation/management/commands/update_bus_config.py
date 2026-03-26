from django.core.management.base import BaseCommand
from allocation.models import BusConfig

class Command(BaseCommand):
    help = 'Update bus configuration with correct capacities'

    def handle(self, *args, **options):
        config, _ = BusConfig.objects.get_or_create(id=1)
        config.college_buses = 7
        config.contract_buses = 8
        config.mini_buses = 1  # Only 1 mini bus available
        config.route_distance = 25.0
        config.fuel_efficiency = 8.0
        config.fuel_price = 100.0
        config.save()
        
        self.stdout.write(
            self.style.SUCCESS(
                'Updated bus configuration:\n'
                '- College Buses: 7 units (50 seats each)\n'
                '- Contract Buses: 8 units (55 seats each)\n'
                '- Mini Bus: 1 unit (20 seats)\n'
                '- Total capacity: 7×50 + 8×55 + 1×20 = 810 seats'
            )
        )