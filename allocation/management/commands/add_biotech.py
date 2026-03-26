from django.core.management.base import BaseCommand
from allocation.models import Student

class Command(BaseCommand):
    help = 'Add BIOTECHNOLOGY department students'

    def handle(self, *args, **options):
        # Add BIOTECHNOLOGY students
        biotech_students = [
            {'name': 'Ravi Kumar', 'department': 'BIOTECHNOLOGY', 'year': '1', 'boarding_point': 'Azhinjialm'},
            {'name': 'Sita Sharma', 'department': 'BIOTECHNOLOGY', 'year': '1', 'boarding_point': 'Feroke'},
            {'name': 'Gita Patel', 'department': 'BIOTECHNOLOGY', 'year': '1', 'boarding_point': 'Calicut'},
            {'name': 'Amit Biotech', 'department': 'BIOTECHNOLOGY', 'year': '2', 'boarding_point': 'Ramanattukara'},
            {'name': 'Priya Biotech', 'department': 'BIOTECHNOLOGY', 'year': '2', 'boarding_point': 'Edavannapara'},
            {'name': 'Raj Biotech', 'department': 'BIOTECHNOLOGY', 'year': '2', 'boarding_point': 'Kondotty'},
            {'name': 'Maya Biotech', 'department': 'BIOTECHNOLOGY', 'year': '3', 'boarding_point': '11th Mile'},
            {'name': 'Dev Biotech', 'department': 'BIOTECHNOLOGY', 'year': '3', 'boarding_point': 'Azhinjialm'},
            {'name': 'Asha Biotech', 'department': 'BIOTECHNOLOGY', 'year': '3', 'boarding_point': 'Feroke'},
        ]
        
        for student_data in biotech_students:
            student, created = Student.objects.get_or_create(
                name=student_data['name'],
                department=student_data['department'],
                year=student_data['year'],
                boarding_point=student_data['boarding_point']
            )
            if created:
                self.stdout.write(f'Created student: {student.name}')
            else:
                self.stdout.write(f'Student already exists: {student.name}')
        
        self.stdout.write(self.style.SUCCESS('Successfully added BIOTECHNOLOGY students'))