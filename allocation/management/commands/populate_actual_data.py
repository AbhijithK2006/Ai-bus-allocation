from django.core.management.base import BaseCommand
from allocation.models import BusRoute, Student, BusConfig

class Command(BaseCommand):
    help = 'Populate database with actual student data from photos'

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
        
        # Student data based on actual photos - organized by boarding point and year
        students_data = []
        
        # Generate students for each route based on actual counts
        route_student_counts = {
            # First Year (from photo 2)
            'Calicut': {'1': 110, '2': 47, '3': 17},
            'Kallai': {'1': 0, '2': 20, '3': 15},
            'Meenchanda': {'1': 30, '2': 46, '3': 19},
            'Kundathode': {'1': 32, '2': 116, '3': 11},
            'Feroke': {'1': 118, '2': 77, '3': 57},
            'Ramanattukara': {'1': 152, '2': 110, '3': 55},
            '11th Mile': {'1': 8, '2': 14, '3': 12},
            'Pengad': {'1': 0, '2': 6, '3': 8},
            'Vazhayoor': {'1': 15, '2': 27, '3': 9},
            'Azhinjilam': {'1': 5, '2': 11, '3': 8},
            'Karad': {'1': 2, '2': 3, '3': 6},
            'Kakkove': {'1': 5, '2': 23, '3': 6},
            'Edavannapara': {'1': 15, '2': 24, '3': 13},
            'Vazhakad': {'1': 5, '2': 12, '3': 11},
            'Dorkadavu': {'1': 32, '2': 19, '3': 23},
            'Akkode': {'1': 49, '2': 50, '3': 3},
            'Kondotty': {'1': 43, '2': 34, '3': 22},
            'Airport Junction': {'1': 7, '2': 1, '3': 7},
            'Pulikkal': {'1': 84, '2': 61, '3': 24}
        }
        
        # Departments distribution
        departments = ['BCA', 'BSc CS', 'BBA', 'B.COM', 'BCOM IF', 'CS', 'AI', 'FT', 'MB', 'PHYSICS', 'PSYCHOLOGY', 'ECONOMICS', 'ENGLISH', 'MULTIMEDIA', 'PUBLIC', 'BBA BCA', 'BT', 'MCOM', 'MA ISLAMIC', 'MC', 'MSW', 'MFT', 'MMB', 'MBT', 'MSC PSY']
        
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
        
        # Update bus configuration based on actual needs
        config, _ = BusConfig.objects.get_or_create(id=1)
        config.college_buses = 7
        config.contract_buses = 8
        config.mini_buses = 3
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
                f'Successfully populated database with actual data:\n'
                f'- 7 main routes with sub-routes\n'
                f'- {total_students} students distributed across all boarding points\n'
                f'- Route totals: {route_totals}\n'
                f'- Total students: {total_students}\n'
                f'- Ready for AI bus allocation!'
            )
        )