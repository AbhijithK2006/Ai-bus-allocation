from django.core.management.base import BaseCommand
from allocation.models import BusRoute, Student, BusConfig

class Command(BaseCommand):
    help = 'Populate database with day scholar data only (excluding hostlers)'

    def handle(self, *args, **options):
        # Clear existing data
        BusRoute.objects.all().delete()
        Student.objects.all().delete()
        
        # Create main routes with sub-routes based on actual data
        routes_data = [
            {
                'main_route': 'Calicut',
                'sub_routes': 'Calicut, Kallai, Meenchanda'
            },
            {
                'main_route': 'Feroke',
                'sub_routes': 'Feroke, Kundathode'
            },
            {
                'main_route': 'Ramanattukara',
                'sub_routes': 'Ramanattukara'
            },
            {
                'main_route': '11th Mile',
                'sub_routes': '11th Mile, Pengad, Vazhayoor'
            },
            {
                'main_route': 'Azhinjilam',
                'sub_routes': 'Azhinjilam, Karad, Kakkove'
            },
            {
                'main_route': 'Edavannapara',
                'sub_routes': 'Edavannapara, Vazhakad, Dorkadavu, Akkode'
            },
            {
                'main_route': 'Kondotty',
                'sub_routes': 'Kondotty, Airport Junction, Pulikkal'
            }
        ]
        
        # Create routes
        for route_data in routes_data:
            BusRoute.objects.create(
                main_route=route_data['main_route'],
                sub_routes=route_data['sub_routes']
            )
        
        # Day scholar student counts only (excluding hostlers from photos)
        route_student_counts = {
            # Based on actual data from photos - DAY SCHOLARS ONLY
            'Calicut': {'1': 110, '2': 47, '3': 17},  # Total: 174
            'Kallai': {'1': 0, '2': 20, '3': 15},     # Total: 35
            'Meenchanda': {'1': 30, '2': 46, '3': 19}, # Total: 95
            'Kundathode': {'1': 32, '2': 116, '3': 11}, # Total: 159
            'Feroke': {'1': 118, '2': 77, '3': 57},   # Total: 252
            'Ramanattukara': {'1': 152, '2': 110, '3': 55}, # Total: 317
            '11th Mile': {'1': 8, '2': 14, '3': 12},  # Total: 34
            'Pengad': {'1': 0, '2': 6, '3': 8},       # Total: 14
            'Vazhayoor': {'1': 15, '2': 27, '3': 9},  # Total: 51
            'Azhinjilam': {'1': 5, '2': 11, '3': 8},  # Total: 24
            'Karad': {'1': 2, '2': 3, '3': 6},        # Total: 11
            'Kakkove': {'1': 5, '2': 23, '3': 6},     # Total: 34
            'Edavannapara': {'1': 15, '2': 24, '3': 13}, # Total: 52
            'Vazhakad': {'1': 5, '2': 12, '3': 11},   # Total: 28
            'Dorkadavu': {'1': 32, '2': 19, '3': 23}, # Total: 74
            'Akkode': {'1': 49, '2': 50, '3': 3},     # Total: 102
            'Kondotty': {'1': 43, '2': 34, '3': 22},  # Total: 99
            'Airport Junction': {'1': 7, '2': 1, '3': 7}, # Total: 15
            'Pulikkal': {'1': 84, '2': 61, '3': 24}   # Total: 169
        }
        
        # Departments distribution
        departments = ['BCA', 'BSc CS', 'BBA', 'B.COM', 'BCOM IF', 'CS', 'AI', 'FT', 'MB', 'PHYSICS', 'PSYCHOLOGY', 'ECONOMICS', 'ENGLISH', 'MULTIMEDIA', 'PUBLIC', 'BBA BCA', 'BT']
        
        students_data = []
        student_id = 1
        
        for boarding_point, year_counts in route_student_counts.items():
            for year, count in year_counts.items():
                for i in range(count):
                    # Distribute students across departments
                    dept_index = (student_id - 1) % len(departments)
                    department = departments[dept_index]
                    
                    students_data.append({
                        'name': f'Student {student_id}',
                        'department': department,
                        'year': year,
                        'boarding_point': boarding_point,
                        'excluded': False,
                        'dismissed': False
                    })
                    student_id += 1
        
        # Create students
        for student_data in students_data:
            Student.objects.create(
                name=student_data['name'],
                department=student_data['department'],
                year=student_data['year'],
                boarding_point=student_data['boarding_point'],
                excluded=student_data['excluded'],
                dismissed=student_data['dismissed']
            )
        
        # Update bus configuration
        config, _ = BusConfig.objects.get_or_create(id=1)
        config.college_buses = 7
        config.contract_buses = 8
        config.mini_buses = 1
        config.route_distance = 25.0
        config.fuel_efficiency = 8.0
        config.fuel_price = 100.0
        config.save()
        
        # Calculate totals for summary
        total_students = len(students_data)
        route_totals = {}
        for route_data in routes_data:
            main_route = route_data['main_route']
            sub_routes = [s.strip() for s in route_data['sub_routes'].split(',')]
            route_total = sum(
                sum(route_student_counts.get(sub_route, {}).values()) 
                for sub_route in sub_routes
            )
            route_totals[main_route] = route_total
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully populated database with DAY SCHOLAR data only:\n'
                f'- 7 main routes with sub-routes\n'
                f'- {total_students} day scholar students (hostlers excluded)\n'
                f'- Route totals: {route_totals}\n'
                f'- Fleet: 7 College buses (50 seats), 8 Contract buses (55 seats), 1 Mini bus (20 seats)\n'
                f'- Total fleet capacity: {7*50 + 8*55 + 1*20} seats\n'
                f'- Ready for AI bus allocation!'
            )
        )