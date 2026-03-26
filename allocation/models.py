from django.db import models
import math

class BusConfig(models.Model):
    college_buses = models.IntegerField(default=7)
    contract_buses = models.IntegerField(default=8)
    mini_buses = models.IntegerField(default=3)
    route_distance = models.FloatField(default=25.0)  # km
    fuel_efficiency = models.FloatField(default=8.0)  # km/liter
    fuel_price = models.FloatField(default=100.0)  # ₹/liter
    
    # Capacity Configuration (Global - Deprecated/Fallback)
    college_capacity = models.IntegerField(default=50)
    contract_capacity = models.IntegerField(default=55)
    mini_capacity = models.IntegerField(default=20)
    
    # Capacity Inventory (Individual - JSON stored as strings)
    # Default: "[50, 50, ...]"
    college_capacities_list = models.TextField(default="[]") 
    contract_capacities_list = models.TextField(default="[]")
    mini_capacities_list = models.TextField(default="[]")
    
    def __str__(self):
        return f"College: {self.college_buses} (Cap: {self.college_capacity}), Contract: {self.contract_buses} (Cap: {self.contract_capacity}), Mini: {self.mini_buses} (Cap: {self.mini_capacity})"
    
    def calculate_fuel_cost(self, buses_count):
        """Calculate fuel cost for given number of buses"""
        round_trip_distance = self.route_distance * 2
        fuel_needed = (round_trip_distance * buses_count) / self.fuel_efficiency
        return fuel_needed * self.fuel_price

class StudentRequest(models.Model):
    student_no = models.CharField(max_length=20)
    place = models.CharField(max_length=100)
    department = models.CharField(max_length=50)
    students_count = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_no} - {self.place} - {self.department}"


class BusAllocation(models.Model):
    place = models.CharField(max_length=100)
    total_students = models.IntegerField()
    buses_needed = models.IntegerField()
    bus_capacity = models.IntegerField(default=40)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.place} - buses: {self.buses_needed}"


class BusRoute(models.Model):
    main_route = models.CharField(max_length=100)
    sub_routes = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.main_route

    def get_sub_routes(self):
        return [s.strip() for s in self.sub_routes.split(',') if s.strip()]


class Student(models.Model):
    admission_number = models.CharField(max_length=20, null=True, blank=True)
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=50)
    year = models.CharField(max_length=1)
    boarding_point = models.CharField(max_length=100)
    excluded = models.BooleanField(default=False)
    dismissed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.department}"

class AllocatedBus(models.Model):
    bus_number = models.IntegerField()
    route_name = models.CharField(max_length=100)
    bus_type = models.CharField(max_length=50) # College, Contract, Mini
    capacity = models.IntegerField()
    current_passengers = models.IntegerField()
    
    # Store additional JSON data if needed, or simple fields
    efficiency = models.FloatField(default=0.0)
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Bus #{self.bus_number} - {self.route_name}"
