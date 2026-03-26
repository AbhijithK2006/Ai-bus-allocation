
import sys
import os

# Add the project directory to the python path
sys.path.append(r'c:\Users\Shiji\Desktop\Ai bus allocation')

import django
from django.conf import settings

# Configure Django settings (minimal needed)
if not settings.configured:
    settings.configure(
        INSTALLED_APPS=['allocation'],
        DATABASES={'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': os.path.join(r'c:\Users\Shiji\Desktop\Ai bus allocation', 'db.sqlite3')}},
    )
    django.setup()

from allocation.advanced_ai_allocator import AdvancedAIBusAllocator

# Mock data
routes_data = {
    'Route A': {'total': 120, 'sub_routes': []}, # Needs ~3 buses (50 cap) or 2 (55 cap) + small
    'Route B': {'total': 30, 'sub_routes': []},  # Needs 1 bus
    'Route C': {'total': 60, 'sub_routes': []},  # Needs 2 buses or 1 large + 1 small
}

fleet_config = {
    'college_buses': 3,   # capacity 50
    'contract_buses': 5,  # capacity 55
    'mini_buses': 5       # capacity 20
}

allocator = AdvancedAIBusAllocator(routes_data, fleet_config)
solution, fitness, analysis = allocator.evolve_with_constraints()

with open('test_output.txt', 'w', encoding='utf-8') as f:
    f.write("Best Solution Allocation:\n")
    for i, (route_name, _) in enumerate(routes_data.items()):
        gene = solution[i]
        f.write(f"{route_name}: College={gene[0]}, Contract={gene[1]}, Mini={gene[2]}\n")

    f.write("\nAnalysis:\n")
    for r, details in analysis['routes'].items():
         f.write(f"{r}: Covered={details['students_covered']}/{details['students_needed']} Buses={details['buses']}\n")
