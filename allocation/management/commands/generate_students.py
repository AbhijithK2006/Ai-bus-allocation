from django.core.management.base import BaseCommand
from allocation.models import Student, BusRoute
import random

class Command(BaseCommand):
    help = 'Generate 150 dummy students'

    def handle(self, *args, **kwargs):
        # Clear existing students
        Student.objects.all().delete()
        
        # Get all boarding points from routes
        routes = BusRoute.objects.all()
        boarding_points = []
        for route in routes:
            boarding_points.extend(route.get_sub_routes())
        
        if not boarding_points:
            self.stdout.write(self.style.ERROR('No boarding points found. Please add routes first.'))
            return
        
        # Student names
        first_names = [
            'Rahul', 'Priya', 'Amit', 'Sneha', 'Vikram', 'Anjali', 'Rohan', 'Kavya',
            'Arjun', 'Divya', 'Karthik', 'Meera', 'Suresh', 'Lakshmi', 'Arun', 'Deepa',
            'Manoj', 'Sruthi', 'Naveen', 'Reshma', 'Ravi', 'Pooja', 'Sanjay', 'Nisha',
            'Aditya', 'Swathi', 'Varun', 'Priyanka', 'Nikhil', 'Ananya', 'Akash', 'Shruti',
            'Kiran', 'Madhuri', 'Rajesh', 'Sowmya', 'Harish', 'Vidya', 'Prakash', 'Ramya',
            'Ashwin', 'Keerthi', 'Ganesh', 'Pavithra', 'Mohan', 'Sangeetha', 'Dinesh', 'Lavanya',
            'Sunil', 'Bhavana'
        ]
        
        last_names = [
            'Kumar', 'Sharma', 'Patel', 'Reddy', 'Singh', 'Verma', 'Gupta', 'Nair',
            'Mehta', 'Iyer', 'Das', 'Menon', 'Krishnan', 'Pillai', 'Raj', 'Babu',
            'Thomas', 'Joseph', 'George', 'Paul', 'John', 'Peter', 'Samuel', 'David'
        ]
        
        departments = ['BCA', 'BSc CS', 'BBA', 'B.COM']
        years = ['1', '2', '3']
        
        # Generate 150 students
        for i in range(150):
            name = f"{random.choice(first_names)} {random.choice(last_names)}"
            department = random.choice(departments)
            year = random.choice(years)
            boarding_point = random.choice(boarding_points)
            
            Student.objects.create(
                name=name,
                department=department,
                year=year,
                boarding_point=boarding_point,
                excluded=False
            )
        
        self.stdout.write(self.style.SUCCESS(f'Successfully created 150 dummy students across {len(boarding_points)} boarding points'))
