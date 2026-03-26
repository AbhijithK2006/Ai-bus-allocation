from django.core.management.base import BaseCommand
from allocation.models import BusRoute, Student, BusConfig

class Command(BaseCommand):
    help = 'Clear all dummy data from database'

    def handle(self, *args, **options):
        # Clear all data
        BusRoute.objects.all().delete()
        Student.objects.all().delete()
        
        # Reset bus configuration to defaults
        config, _ = BusConfig.objects.get_or_create(id=1)
        config.college_buses = 7
        config.contract_buses = 8
        config.mini_buses = 3
        config.route_distance = 25.0
        config.fuel_efficiency = 8.0
        config.fuel_price = 100.0
        config.save()
        
        self.stdout.write(
            self.style.SUCCESS(
                'Successfully cleared all dummy data:\n'
                '- All routes deleted\n'
                '- All students deleted\n'
                '- Bus configuration reset to defaults\n'
                'Ready for actual data input!'
            )
        )