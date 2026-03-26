from django.contrib import admin
from .models import StudentRequest, BusAllocation, BusRoute, Student

admin.site.register(StudentRequest)
admin.site.register(BusAllocation)
admin.site.register(BusRoute)
admin.site.register(Student)
