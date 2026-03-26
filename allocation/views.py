from django.shortcuts import render, redirect
from .models import StudentRequest, BusAllocation, BusRoute, Student, BusConfig, AllocatedBus
try:
    import pandas as pd
except ImportError:
    pd = None

BUS_CAPACITY = 40

# Bus routes from 7 boarding points
BUS_ROUTES = [
    'Azhinjialm',
    'Feroke',
    'Ramanattukara',
    '11th Mile',
    'Calicut',
    'Edavannapara',
    'Kondotty'
]

# Sample data
DEPARTMENT_DATA = [
    {'name': 'BCA - Year 1', 'count': 45},
    {'name': 'BCA - Year 2', 'count': 38},
    {'name': 'BCA - Year 3', 'count': 42},
    {'name': 'BSc CS - Year 1', 'count': 52},
    {'name': 'BSc CS - Year 2', 'count': 48},
    {'name': 'BSc CS - Year 3', 'count': 44},
    {'name': 'BBA - Year 1', 'count': 35},
    {'name': 'BBA - Year 2', 'count': 32},
    {'name': 'BBA - Year 3', 'count': 30},
    {'name': 'B.COM - Year 1', 'count': 55},
    {'name': 'B.COM - Year 2', 'count': 50},
    {'name': 'B.COM - Year 3', 'count': 47},
]

STUDENT_DATA = [
    {'id': 'S001', 'name': 'Rahul Kumar', 'department': 'BCA', 'year': '1', 'route': 'Azhinjialm'},
    {'id': 'S002', 'name': 'Priya Sharma', 'department': 'BSc CS', 'year': '2', 'route': 'Feroke'},
    {'id': 'S003', 'name': 'Amit Patel', 'department': 'BBA', 'year': '1', 'route': 'Ramanattukara'},
    {'id': 'S004', 'name': 'Sneha Reddy', 'department': 'B.COM', 'year': '3', 'route': '11th Mile'},
    {'id': 'S005', 'name': 'Vikram Singh', 'department': 'BCA', 'year': '2', 'route': 'Calicut'},
    {'id': 'S006', 'name': 'Anjali Verma', 'department': 'BSc CS', 'year': '1', 'route': 'Edavannapara'},
    {'id': 'S007', 'name': 'Rohan Gupta', 'department': 'BBA', 'year': '3', 'route': 'Kondotty'},
    {'id': 'S008', 'name': 'Kavya Nair', 'department': 'B.COM', 'year': '2', 'route': 'Azhinjialm'},
    {'id': 'S009', 'name': 'Arjun Mehta', 'department': 'BCA', 'year': '3', 'route': 'Feroke'},
    {'id': 'S010', 'name': 'Divya Iyer', 'department': 'BSc CS', 'year': '3', 'route': 'Ramanattukara'},
    {'id': 'S011', 'name': 'Karthik Nair', 'department': 'BCA', 'year': '1', 'route': '11th Mile'},
    {'id': 'S012', 'name': 'Meera Das', 'department': 'B.COM', 'year': '1', 'route': 'Calicut'},
    {'id': 'S013', 'name': 'Suresh Kumar', 'department': 'BBA', 'year': '2', 'route': 'Edavannapara'},
    {'id': 'S014', 'name': 'Lakshmi Menon', 'department': 'BSc CS', 'year': '2', 'route': 'Kondotty'},
    {'id': 'S015', 'name': 'Arun Raj', 'department': 'BCA', 'year': '3', 'route': 'Azhinjialm'},
    {'id': 'S016', 'name': 'Deepa Krishnan', 'department': 'B.COM', 'year': '2', 'route': 'Feroke'},
    {'id': 'S017', 'name': 'Manoj Kumar', 'department': 'BBA', 'year': '1', 'route': 'Ramanattukara'},
    {'id': 'S018', 'name': 'Sruthi Pillai', 'department': 'BSc CS', 'year': '3', 'route': '11th Mile'},
    {'id': 'S019', 'name': 'Naveen Babu', 'department': 'BCA', 'year': '2', 'route': 'Calicut'},
    {'id': 'S020', 'name': 'Reshma Thomas', 'department': 'B.COM', 'year': '3', 'route': 'Edavannapara'},
    {'id': 'S021', 'name': 'Ravi Biotech', 'department': 'BIOTECHNOLOGY', 'year': '1', 'route': 'Azhinjialm'},
    {'id': 'S022', 'name': 'Sita Biotech', 'department': 'BIOTECHNOLOGY', 'year': '2', 'route': 'Feroke'},
    {'id': 'S023', 'name': 'Gita Biotech', 'department': 'BIOTECHNOLOGY', 'year': '3', 'route': 'Calicut'},
    {'id': 'S024', 'name': 'Aditi Sharma', 'department': 'BIOTECHNOLOGY', 'year': '1', 'route': 'Feroke'},
    {'id': 'S025', 'name': 'Kiran Patel', 'department': 'BIOTECHNOLOGY', 'year': '2', 'route': 'Ramanattukara'},
    {'id': 'S026', 'name': 'Neha Singh', 'department': 'BIOTECHNOLOGY', 'year': '3', 'route': '11th Mile'},
    {'id': 'S027', 'name': 'Rohit Kumar', 'department': 'BIOTECHNOLOGY', 'year': '1', 'route': 'Kondotty'},
    {'id': 'S028', 'name': 'Pooja Reddy', 'department': 'BIOTECHNOLOGY', 'year': '2', 'route': 'Edavannapara'},
    {'id': 'S029', 'name': 'Arjun Das', 'department': 'BIOTECHNOLOGY', 'year': '3', 'route': 'Azhinjialm'},
    {'id': 'S030', 'name': 'Meera Nair', 'department': 'BIOTECHNOLOGY', 'year': '1', 'route': 'Calicut'},
    {'id': 'S031', 'name': 'Vikash Gupta', 'department': 'BIOTECHNOLOGY', 'year': '2', 'route': 'Feroke'},
    {'id': 'S032', 'name': 'Shreya Iyer', 'department': 'BIOTECHNOLOGY', 'year': '3', 'route': 'Ramanattukara'},
    {'id': 'S033', 'name': 'Rajesh Menon', 'department': 'BIOTECHNOLOGY', 'year': '1', 'route': '11th Mile'},
    {'id': 'S034', 'name': 'Kavitha Pillai', 'department': 'BIOTECHNOLOGY', 'year': '2', 'route': 'Kondotty'},
    {'id': 'S035', 'name': 'Sunil Raj', 'department': 'BIOTECHNOLOGY', 'year': '3', 'route': 'Edavannapara'},
    {'id': 'S036', 'name': 'Deepika Thomas', 'department': 'BIOTECHNOLOGY', 'year': '1', 'route': 'Azhinjialm'},
    {'id': 'S037', 'name': 'Anil Kumar', 'department': 'BIOTECHNOLOGY', 'year': '2', 'route': 'Calicut'},
    {'id': 'S038', 'name': 'Priyanka Verma', 'department': 'BIOTECHNOLOGY', 'year': '3', 'route': 'Feroke'},
    {'id': 'S039', 'name': 'Manoj Nair', 'department': 'BIOTECHNOLOGY', 'year': '1', 'route': 'Ramanattukara'},
    {'id': 'S040', 'name': 'Swathi Das', 'department': 'BIOTECHNOLOGY', 'year': '2', 'route': '11th Mile'},
    {'id': 'S041', 'name': 'Ravi Krishnan', 'department': 'BIOTECHNOLOGY', 'year': '3', 'route': 'Kondotty'},
    {'id': 'S042', 'name': 'Anjana Babu', 'department': 'BIOTECHNOLOGY', 'year': '1', 'route': 'Edavannapara'},
    {'id': 'S043', 'name': 'Nithin Pillai', 'department': 'BIOTECHNOLOGY', 'year': '2', 'route': 'Azhinjialm'},
]

def bus_info(request):
    all_routes = BusRoute.objects.all().order_by('-created_at')
    routes_data = []
    for route in all_routes:
        routes_data.append({
            'main_route': route.main_route,
            'sub_routes': route.get_sub_routes()
        })
    
    config, _ = BusConfig.objects.get_or_create(id=1, defaults={'college_buses': 7, 'contract_buses': 8})
    
    # Analytics data
    students = Student.objects.all()
    total_students = students.count()
    active_students = students.filter(excluded=False, dismissed=False).count()
    excluded_students = students.filter(excluded=True).count()
    dismissed_students = students.filter(dismissed=True).count()
    total_routes = all_routes.count()
    total_boarding_points = sum(len(r['sub_routes']) for r in routes_data)
    
    return render(request, 'allocation/bus_info.html', {
        'all_routes': routes_data,
        'college_buses': config.college_buses,
        'contract_buses': config.contract_buses,
        'mini_buses': config.mini_buses,
        'total_students': total_students,
        'active_students': active_students,
        'excluded_students': excluded_students,
        'dismissed_students': dismissed_students,
        'total_routes': total_routes,
        'total_boarding_points': total_boarding_points
    })

def routes_view(request):
    all_routes = BusRoute.objects.all().order_by('-created_at')
    students = Student.objects.all()
    config, _ = BusConfig.objects.get_or_create(id=1, defaults={'college_buses': 7, 'contract_buses': 8})
    
    # Get dismissed classes
    dismissed_classes = []
    for year in ['1', '2', '3']:
        for dept in ['BCA', 'BSc CS', 'BBA', 'B.COM']:
            if students.filter(year=year, department=dept, dismissed=True).exists():
                dismissed_classes.append({'year': year, 'department': dept})
    
    routes_data = []
    for route in all_routes:
        sub_routes_data = []
        route_total = 0
        
        for sub in route.get_sub_routes():
            # Get students for this boarding point
            boarding_students = students.filter(boarding_point=sub)
            
            import json
            stats_dict = {}
            for student in boarding_students:
                year = student.year
                dept = student.department
                if year not in stats_dict:
                    stats_dict[year] = {}
                if dept not in stats_dict[year]:
                    stats_dict[year][dept] = {'count': 0, 'students': [], 'excluded': False, 'dismissed': False}
                stats_dict[year][dept]['count'] += 1
                stats_dict[year][dept]['students'].append(student.name)
                if student.excluded:
                    stats_dict[year][dept]['excluded'] = True
                if student.dismissed:
                    stats_dict[year][dept]['dismissed'] = True
            
            total = boarding_students.filter(excluded=False, dismissed=False).count()
            route_total += total
            
            sub_routes_data.append({
                'name': sub,
                'total': total,
                'stats': stats_dict
            })
        
        routes_data.append({
            'id': route.id,
            'main_route': route.main_route,
            'sub_routes': sub_routes_data,
            'sub_routes_str': route.sub_routes,
            'route_total': route_total
        })
    
    import json
    # Parse lists for template (safely)
    try:
        college_list = json.loads(config.college_capacities_list) if config.college_capacities_list else []
    except: college_list = []
    
    try:
        contract_list = json.loads(config.contract_capacities_list) if config.contract_capacities_list else []
    except: contract_list = []
    
    try:
        mini_list = json.loads(config.mini_capacities_list) if config.mini_capacities_list else []
    except: mini_list = []

    return render(request, 'allocation/routes.html', {
        'all_routes': routes_data,
        'college_buses': config.college_buses,
        'contract_buses': config.contract_buses,
        'mini_buses': config.mini_buses,
        'college_capacity': config.college_capacity,
        'contract_capacity': config.contract_capacity,
        'mini_capacity': config.mini_capacity,
        'college_capacities_list': json.dumps(college_list),
        'contract_capacities_list': json.dumps(contract_list),
        'mini_capacities_list': json.dumps(mini_list),
        'dismissed_classes': dismissed_classes
    })

def add_route(request):
    if request.method == 'POST':
        main_route = request.POST.get('main_route')
        sub_routes_list = request.POST.getlist('sub_routes[]')
        sub_routes = ','.join([s for s in sub_routes_list if s.strip()])
        
        BusRoute.objects.create(
            main_route=main_route,
            sub_routes=sub_routes
        )
    return redirect('routes')

def delete_route(request, route_id):
    if request.method == 'POST':
        BusRoute.objects.filter(id=route_id).delete()
    return redirect('routes')

def edit_route(request, route_id):
    if request.method == 'POST':
        main_route = request.POST.get('main_route')
        sub_routes_list = request.POST.getlist('sub_routes[]')
        sub_routes = ','.join([s for s in sub_routes_list if s.strip()])
        
        BusRoute.objects.filter(id=route_id).update(
            main_route=main_route,
            sub_routes=sub_routes
        )
    return redirect('routes')

def exclude_dept(request):
    if request.method == 'POST':
        import json
        data = json.loads(request.body)
        boarding_point = data.get('boarding_point')
        year = data.get('year')
        department = data.get('department')
        
        students = Student.objects.filter(
            boarding_point=boarding_point,
            year=year,
            department=department
        )
        
        # Toggle excluded status
        for student in students:
            student.excluded = not student.excluded
            student.save()
        
        return redirect('routes')
    return redirect('routes')

def dismiss_class(request):
    if request.method == 'POST':
        import json
        data = json.loads(request.body)
        boarding_point = data.get('boarding_point')
        year = data.get('year')
        department = data.get('department')
        
        students = Student.objects.filter(
            boarding_point=boarding_point,
            year=year,
            department=department
        )
        
        # Toggle dismissed status
        for student in students:
            student.dismissed = not student.dismissed
            student.save()
        
        return redirect('routes')
    return redirect('routes')

def apply_changes(request):
    if request.method == 'POST':
        import json
        data = json.loads(request.body)
        boarding_point = data.get('boarding_point')
        changes = data.get('changes', [])
        
        for change in changes:
            year = change.get('year')
            department = change.get('department')
            excluded = change.get('excluded', False)
            dismissed = change.get('dismissed', False)
            
            students = Student.objects.filter(
                boarding_point=boarding_point,
                year=year,
                department=department
            )
            
            for student in students:
                student.excluded = excluded
                student.dismissed = dismissed
                student.save()
        
        from django.http import JsonResponse
        return JsonResponse({'status': 'success'})
    return redirect('routes')

def reset_all(request):
    if request.method == 'POST':
        # Reset all students to active status
        Student.objects.all().update(excluded=False, dismissed=False)
        from django.http import JsonResponse
        return JsonResponse({'status': 'success'})
    return redirect('routes')

def update_bus_config(request):
    if request.method == 'POST':
        college = int(request.POST.get('college_buses', 7))
        contract = int(request.POST.get('contract_buses', 8))
        mini = int(request.POST.get('mini_buses', 3))
        
        college_cap = int(request.POST.get('college_capacity', 50))
        contract_cap = int(request.POST.get('contract_capacity', 55))
        mini_cap = int(request.POST.get('mini_capacity', 20))
        
        # Parse individual lists
        import json
        college_list = request.POST.get('college_capacities_list', '[]')
        contract_list = request.POST.get('contract_capacities_list', '[]')
        mini_list = request.POST.get('mini_capacities_list', '[]')

        config, _ = BusConfig.objects.get_or_create(id=1)
        config.college_buses = college
        config.contract_buses = contract
        config.mini_buses = mini
        
        config.college_capacity = college_cap
        config.contract_capacity = contract_cap
        config.mini_capacity = mini_cap
        
        config.college_capacities_list = college_list
        config.contract_capacities_list = contract_list
        config.mini_capacities_list = mini_list
        
        config.save()
    return redirect('routes')

def dismiss_class_global(request):
    if request.method == 'POST':
        year = request.POST.get('year')
        department = request.POST.get('department')
        action = request.POST.get('action')
        
        students = Student.objects.filter(year=year, department=department)
        if action == 'dismiss':
            students.update(dismissed=True, excluded=False)
        else:
            students.update(dismissed=False)
            
        from django.http import JsonResponse
        return JsonResponse({'status': 'success', 'action': action, 'year': year, 'department': department})
    return redirect(request.META.get('HTTP_REFERER', 'routes'))

def dismiss_year(request):
    if request.method == 'POST':
        year = request.POST.get('year')
        action = request.POST.get('action') # 'dismiss' or 'restore'
        
        students = Student.objects.filter(year=year)
        if action == 'dismiss':
            students.update(dismissed=True, excluded=False)
        else:
            students.update(dismissed=False)
            
        from django.http import JsonResponse
        return JsonResponse({'status': 'success', 'action': action, 'year': year})
    return redirect('year_selection')

def allocate_buses_ai(request):
    from .advanced_ai_allocator import AdvancedAIBusAllocator
    
    routes = BusRoute.objects.all()
    students = Student.objects.filter(excluded=False, dismissed=False)
    
    config, _ = BusConfig.objects.get_or_create(id=1, defaults={
        'college_buses': 7, 'contract_buses': 8, 'mini_buses': 1, 'route_distance': 25.0,
        'fuel_efficiency': 8.0, 'fuel_price': 100.0,
        'college_capacity': 50, 'contract_capacity': 55, 'mini_capacity': 20
    })
    
    # Prepare data for Advanced AI
    routes_data = {}
    total_active_students = 0
    
    for route in routes:
        route_total = 0
        sub_route_details = []
        
        for sub in route.get_sub_routes():
            count = students.filter(boarding_point=sub).count()
            if count > 0:
                sub_route_details.append({'name': sub, 'count': count})
                route_total += count
        
        if route_total > 0:
            routes_data[route.main_route] = {
                'total': route_total,
                'sub_routes': route.get_sub_routes(),
                'sub_route_details': sub_route_details
            }
            total_active_students += route_total
    
    # ADVANCED AI ALLOCATION WITH CAPACITY CONSTRAINTS
    import json
    # Parse inventories
    college_inv = json.loads(config.college_capacities_list) if config.college_capacities_list else []
    contract_inv = json.loads(config.contract_capacities_list) if config.contract_capacities_list else []
    mini_inv = json.loads(config.mini_capacities_list) if config.mini_capacities_list else []
    
    # Fallback if lists empty (using global averages)
    if not college_inv: college_inv = [config.college_capacity] * config.college_buses
    if not contract_inv: contract_inv = [config.contract_capacity] * config.contract_buses
    if not mini_inv: mini_inv = [config.mini_capacity] * config.mini_buses

    fleet_config = {
        'college_buses': config.college_buses,
        'contract_buses': config.contract_buses,
        'mini_buses': config.mini_buses,
        'college_capacity': config.college_capacity,
        'contract_capacity': config.contract_capacity,
        'mini_capacity': config.mini_capacity,
        'college_inventory': college_inv,
        'contract_inventory': contract_inv,
        'mini_inventory': mini_inv
    }
    
    # Initialize Advanced AI
    ai_allocator = AdvancedAIBusAllocator(routes_data, fleet_config)
    
    # Analyze capacity constraints
    deficit, suggestions = ai_allocator.analyze_capacity_deficit()
    
    # Run AI optimization
    best_solution, fitness_score, analysis = ai_allocator.evolve_with_constraints()
    
    # Convert AI result to display format
    optimized_routes = []
    college_buses_used = 0
    contract_buses_used = 0
    mini_buses_used = 0
    global_bus_counter = 1
    
    for i, (route_name, route_data) in enumerate(routes_data.items()):
        # Retrieve detailed assignment from AI analysis
        route_analysis = analysis['routes'].get(route_name, {})
        assigned_buses_details = route_analysis.get('assigned_buses', [])
        
        route_buses = []
        route_capacity = 0
        total_passengers_for_route = route_data['total']
        passengers_assigned_so_far = 0

        for bus_detail in assigned_buses_details:
            bus_type = bus_detail['type']
            capacity = bus_detail['capacity']
            route_capacity += capacity
            
            # Update global counters
            if bus_type == 'College Bus': college_buses_used += 1
            elif bus_type == 'Contract Bus': contract_buses_used += 1
            elif bus_type == 'Mini Bus': mini_buses_used += 1
            
            # Calculate passengers for this bus
            remaining_students = max(0, total_passengers_for_route - passengers_assigned_so_far)
            passengers = min(remaining_students, capacity)
            passengers_assigned_so_far += passengers
            
            efficiency = round((passengers / capacity) * 100, 1) if capacity > 0 else 0
            
            route_buses.append({
                'bus_number': global_bus_counter,
                'type': bus_type,
                'capacity': capacity,
                'passengers': passengers,
                'efficiency': efficiency,
                'efficiency_class': 'efficiency-high' if efficiency >= 80 else 'efficiency-medium',
                'efficiency_color': 'Green' if efficiency >= 80 else 'Yellow',
                'icon': '🤖'
            })
            global_bus_counter += 1
            
        optimized_routes.append({
            'boarding_point': route_name,
            'students': route_data['total'],
            'buses': route_buses,
            'sub_routes': route_data['sub_routes'],
            'sub_route_details': route_data.get('sub_route_details', []),
            'merged': False,
            'ai_optimized': True,
            'coverage': analysis['routes'][route_name]['students_covered'],
            'route_distance': analysis['routes'][route_name]['route_distance'],
            'fuel_cost': analysis['routes'][route_name]['fuel_cost'],
            'total_capacity': route_capacity
        })
    
    # Calculate metrics
    total_buses = college_buses_used + contract_buses_used + mini_buses_used
    fuel_cost = config.calculate_fuel_cost(total_buses)

    # AI-specific recommendations with route optimization
    recommendations = [
        f'🤖 Priority-Based AI optimized routes (College > Contract > Mini)',
        f'🎯 Coverage: {analysis["total_students_covered"]}/{analysis["total_students_needed"]} students ({analysis["coverage_percentage"]:.1f}%)',
        f'📊 Overall Efficiency: {analysis["overall_efficiency"]:.1f}%',
        f'🚌 Fleet: {college_buses_used}/{config.college_buses} College, {contract_buses_used}/{config.contract_buses} Contract, {mini_buses_used}/{config.mini_buses} Mini',
        f'⛽ Route Optimization: ₹{analysis["total_fuel_cost"]:.0f} total fuel cost',
        f'🛣️ Avg fuel cost per route: ₹{analysis["avg_fuel_cost_per_route"]:.0f}'
    ]
    
    # Add capacity constraint suggestions
    if deficit > 0:
        recommendations.extend([f'⚠️ {suggestion}' for suggestion in suggestions])
    
    # SAVE TO DATABASE
    AllocatedBus.objects.all().delete() # Clear previous results
    
    saved_buses_count = 0
    for route_info in optimized_routes:
        for bus in route_info['buses']:
            AllocatedBus.objects.create(
                bus_number=bus['bus_number'],
                route_name=route_info['boarding_point'],
                bus_type=bus['type'],
                capacity=bus['capacity'],
                current_passengers=bus['passengers'],
                efficiency=bus['efficiency']
            )
            saved_buses_count += 1
            
    # Also save recommendations / metrics to session or re-calculate?
    # For simplicity, we can recalculate metrics in the view view, or store simple stats in session.
    # Let's re-calculate in the view view to keep it dynamic if capacity changes.
    
    # Store temporary analysis data in session for the results view to consume 
    # (since we don't have models for analysis results yet and they are complex)
    request.session['last_allocation_analysis'] = {
        'total_capacity': analysis['total_capacity'],
        'overall_efficiency': analysis['overall_efficiency'],
        'coverage_percentage': analysis['coverage_percentage'],
        'fitness_score': fitness_score,
        'capacity_deficit': deficit,
         # Store simple list of recommendations strings
        'recommendations': recommendations
    }

    return redirect('allocation_result_view')

def student_info(request):
    students_data = Student.objects.filter(name__startswith='Department - ').exclude(name__startswith='Department - ').union(
        Student.objects.exclude(name__startswith='Department - ')
    ).order_by('-created_at')
    all_routes = BusRoute.objects.all()
    boarding_points = []
    for route in all_routes:
        boarding_points.extend(route.get_sub_routes())
    
    # Get unique departments from students
    departments = Student.objects.values_list('department', flat=True).distinct().order_by('department')
    # Collect unique cleaned years
    unique_years = set()
    
    students = []
    import re
    for student in students_data:
        if not student.name.startswith('Department - '):
            # Clean year for display
            display_year = student.year
            year_match = re.search(r'\d+', str(student.year))
            if year_match:
               display_year = year_match.group(0)
            
            unique_years.add(display_year)
            
            students.append({
                'id': student.id,
                'admission_number': student.admission_number,
                'name': student.name,
                'department': student.department,
                'year': display_year,
                'boarding_point': student.boarding_point
            })
    
    # Sort years numerically for filter
    years = sorted(list(unique_years), key=lambda x: int(x) if x.isdigit() else x)
    
    return render(request, 'allocation/student_info.html', {
        'students': students,
        'boarding_points': boarding_points,
        'departments': departments,
        'years': years,
        'pandas_installed': pd is not None
    })

def add_student(request):
    if request.method == 'POST':
        admission_number = request.POST.get('admission_number')
        name = request.POST.get('name')
        department = request.POST.get('department')
        year = request.POST.get('year')
        boarding_point = request.POST.get('boarding_point')
        
        # Clean year input
        import re
        year_match = re.search(r'\d+', str(year))
        if year_match:
            year = year_match.group(0)

        Student.objects.create(
            admission_number=admission_number,
            name=name,
            department=department,
            year=year,
            boarding_point=boarding_point,
            excluded=False,
            dismissed=False
        )
    return redirect('student_info')

def upload_students(request):
    if pd is None:
        print("Pandas is not installed yet.")
        return redirect('student_info')
        
    if request.method == 'POST' and request.FILES.get('excel_file'):
        excel_file = request.FILES['excel_file']
        try:
            df = pd.read_excel(excel_file)
            
            # Normalize column names: strip whitespace and lowercase
            df.columns = df.columns.astype(str).str.strip().str.lower()
            
            # Helper to safely get value from row
            def get_val(row, default_keys):
                for key in default_keys:
                    key = key.lower()
                    if key in df.columns:
                        return row[key]
                return None

            count = 0
            for index, row in df.iterrows():
                admission_number = get_val(row, ['Admission No', 'Admission Number', 'Adm No'])
                name = get_val(row, ['Name', 'Student Name'])
                dept = get_val(row, ['Department', 'Dept'])
                year = get_val(row, ['Year', 'Yr'])
                boarding_point = get_val(row, ['Boarding Point', 'Route', 'Place'])
                
                if name and dept and year and boarding_point:
                    # Basic validation or conversion if needed
                    year = str(year).replace('.0', '')
                    # Extract only digits for year
                    import re
                    year_match = re.search(r'\d+', year)
                    if year_match:
                        year = year_match.group(0)
                    if admission_number:
                         admission_number = str(admission_number).replace('.0', '')
                    
                    Student.objects.create(
                        admission_number=admission_number,
                        name=name,
                        department=dept,
                        year=year,
                        boarding_point=boarding_point,
                        excluded=False,
                        dismissed=False
                    )
                    count += 1
            
            print(f"Uploaded {count} students.")
        except Exception as e:
            print(f"Error uploading Excel: {e}")
            pass
            
    return redirect('student_info')

def edit_student(request, student_id):
    print(f"Edit request received for student {student_id}")
    if request.method == 'POST':
        try:
            student = Student.objects.get(id=student_id)
            print(f"Updating student: {student.name}")
            student.admission_number = request.POST.get('admission_number')
            student.name = request.POST.get('name')
            student.department = request.POST.get('department')
            
            # Clean year input
            raw_year = request.POST.get('year')
            import re
            year_match = re.search(r'\d+', str(raw_year))
            if year_match:
                student.year = year_match.group(0)
            else:
                student.year = raw_year
                
            student.boarding_point = request.POST.get('boarding_point')
            student.save()
            print("Student updated successfully.")
        except Student.DoesNotExist:
            print(f"Student {student_id} not found.")
            pass
        except Exception as e:
            print(f"Error updating student: {e}")
    return redirect('student_info')

def delete_student(request, student_id):
    if request.method == 'POST':
        Student.objects.filter(id=student_id).delete()
    return redirect('student_info')

def delete_bulk_students(request):
    print("Received bulk delete request")
    if request.method == 'POST':
        import json
        try:
            data = json.loads(request.body)
            student_ids = data.get('student_ids', [])
            print(f"Deleting students with IDs: {student_ids}")
            
            if student_ids:
                # Ensure IDs are integers to be safe with SQLite
                int_ids = [int(sid) for sid in student_ids if str(sid).isdigit()]
                count, _ = Student.objects.filter(id__in=int_ids).delete()
                print(f"Deleted {count} students.")
            
            from django.http import JsonResponse
            return JsonResponse({'status': 'success'})
        except Exception as e:
            print(f"Error in bulk delete: {e}")
            from django.http import JsonResponse
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return redirect('student_info')

def delete_all_students(request):
    if request.method == 'POST':
        Student.objects.all().delete()
    return redirect('student_info')

def year_selection(request):
    students = Student.objects.all()
    dismissed_classes = []
    
    # Get all unique departments across all years
    all_departments = students.values_list('department', flat=True).distinct()
    
    # Get all unique years
    years = students.values_list('year', flat=True).distinct().order_by('year')
    
    # Check for dismissed classes dynamically
    for year in years:
        for dept in all_departments:
            if students.filter(year=year, department=dept, dismissed=True).exists():
                dismissed_classes.append({'year': year, 'department': dept})
    
    # Get departments by year from database (dynamic)
    departments_by_year = {}
    for year in years:
        if year: 
            depts = students.filter(year=year).values_list('department', flat=True).distinct().order_by('department')
            # Check if all students in this year are dismissed
            all_dismissed = not students.filter(year=year, dismissed=False).exists() and students.filter(year=year).exists()
            
            departments_by_year[year] = {
                'departments': depts,
                'all_dismissed': all_dismissed
            }
    
    # Sort numeric years if possible, otherwise alphabetic
    # Not strictly necessary if string sorting is okay. 
    # For "1st Year", "2nd Year", standard string sort works ok-ish but "10th" comes after "1st".
    # We'll leave basic sorting for now.
    
    return render(request, "allocation/year_selection.html", {
        'dismissed_classes': dismissed_classes,
        'departments_by_year': departments_by_year
    })

def delete_department(request):
    if request.method == 'POST':
        import json
        data = json.loads(request.body)
        year = data.get('year')
        department = data.get('department')
        
        # Delete all students in this department and year
        Student.objects.filter(year=year, department=department).delete()
        
        from django.http import JsonResponse
        return JsonResponse({'status': 'success'})
    return redirect('year_selection')

def add_department(request):
    if request.method == 'POST':
        year = request.POST.get('year')
        department = request.POST.get('department')
        
        # Check if department already exists for this year
        if not Student.objects.filter(year=year, department=department).exists():
            # Create a placeholder student to make department appear
            Student.objects.create(
                name=f'Department - {department}',
                department=department,
                year=year,
                boarding_point='Azhinjialm',
                excluded=False,
                dismissed=False
            )
    return redirect('year_selection')

def home(request):
    if request.method == "POST":
        student_no = request.POST.get("student_no")
        place = request.POST.get("place")
        department = request.POST.get("department")
        students_count = request.POST.get("students_count")

        StudentRequest.objects.create(
            student_no=student_no,
            place=place,
            department=department,
            students_count=students_count
        )
        return redirect("home")

    requests = StudentRequest.objects.all().order_by("-created_at")
    allocations = BusAllocation.objects.all().order_by("-created_at")

    return render(request, "allocation/home.html", {
        "requests": requests,
        "allocations": allocations
    })


def allocate_buses(request):
    BusAllocation.objects.all().delete()

    places = StudentRequest.objects.values("place").annotate(total=Sum("students_count"))

    for p in places:
        total_students = p["total"]
        buses_needed = (total_students + BUS_CAPACITY - 1) // BUS_CAPACITY

        BusAllocation.objects.create(
            place=p["place"],
            total_students=total_students,
            buses_needed=buses_needed,
            bus_capacity=BUS_CAPACITY
        )

    return redirect("home")




def allocation_result_view(request):
    config = BusConfig.objects.get(id=1)
    allocated_buses = AllocatedBus.objects.all().order_by('route_name', 'bus_number')
    
    # Reconstruct the structure expected by the template
    # Structure: list of dicts: {'boarding_point': name, 'students': total, 'total_capacity': cap, 'buses': [bus_objects]}
    
    allocations_map = {}
    
    for bus in allocated_buses:
        if bus.route_name not in allocations_map:
            # Need to get original route total? Or calculate from buses?
            # Calculating from buses (current_passengers) gives assigned students.
            # Original total requested students might be lost if we don't save it.
            # For now, let's sum up passengers as 'students'.
            allocations_map[bus.route_name] = {
                'boarding_point': bus.route_name,
                'students': 0,
                'total_capacity': 0,
                'buses': [],
                'sub_routes': [] # We'll miss sub-routes list if not saved.
            }
            # Try to fetch sub-routes from BusRoute model to fill details
            try:
                route_obj = BusRoute.objects.get(main_route=bus.route_name)
                allocations_map[bus.route_name]['sub_routes'] = route_obj.get_sub_routes()
            except BusRoute.DoesNotExist:
                pass

        allocations_map[bus.route_name]['buses'].append({
            'id': bus.id, # IMPORTANT for editing
            'bus_number': bus.bus_number,
            'type': bus.bus_type,
            'capacity': bus.capacity,
            'passengers': bus.current_passengers,
            'efficiency': bus.efficiency,
            'efficiency_class': 'efficiency-high' if bus.efficiency >= 80 else 'efficiency-medium' if bus.efficiency >= 50 else 'efficiency-low',
        })
        allocations_map[bus.route_name]['students'] += bus.current_passengers
        allocations_map[bus.route_name]['total_capacity'] += bus.capacity
        
        # Calculate true total demand (seated + standing)
        # We did this in the init block, but let's ensure it's robust or do it effectively.
        # Actually, let's do it after the loop or ensure the init block covers it.
        # Limitation: The init block I wrote in my thought process isn't in the code yet. 
        # I need to insert the logic inside the `if bus.route_name not in allocations_map:` block.
        # But this replace_file_content targets the loop end.
        
    # Post-process to calculate standing
    for route_name, route_data in allocations_map.items():
        # Get true demand from DB
        try:
            route_obj = BusRoute.objects.get(main_route=route_name)
            sub_routes = route_obj.get_sub_routes()
            true_total = Student.objects.filter(boarding_point__in=sub_routes, excluded=False, dismissed=False).count()
        except BusRoute.DoesNotExist:
            # Fallback: maybe the route name is the boarding point itself
            true_total = Student.objects.filter(boarding_point=route_name, excluded=False, dismissed=False).count()
            
        route_data['true_total_students'] = true_total
        route_data['standing'] = max(0, true_total - route_data['total_capacity'])
        
        # Update 'students' display to show Total (Seated + Standing) if that's what "Students" badge implies.
        # Or keep 'students' as seated and show 'standing' separately.
        # User asked for "Perfect calculation" and "Standing capacity view".
        # Let's make 'students' = true_total (Total Demand) and adds a separate standing badge.
        route_data['students'] = true_total

    # Convert map to list
    optimized_routes = list(allocations_map.values())
    
    # Get analysis from session if available
    analysis = request.session.get('last_allocation_analysis', {
        'total_capacity': 0, 'overall_efficiency': 0, 'coverage_percentage': 0, 'fitness_score': 0, 'recommendations': []
    })
    
    # Recalculate totals based on current DB state (in case of edits)
    total_college = allocated_buses.filter(bus_type='College Bus').count()
    total_contract = allocated_buses.filter(bus_type='Contract Bus').count()
    total_mini = allocated_buses.filter(bus_type='Mini Bus').count()
    total_buses = allocated_buses.count()
    total_capacity = sum(b.capacity for b in allocated_buses)
    total_passengers = sum(b.current_passengers for b in allocated_buses)
    
    # Recalculate efficiency status dynamically
    coverage = analysis.get('coverage_percentage', 0)
    if coverage >= 95:
        efficiency_status = 'AI Optimized'
        efficiency_color = 'Green'
        efficiency_message = 'AI achieved near-complete coverage within constraints!'
    elif coverage >= 80:
        efficiency_status = 'AI Enhanced'
        efficiency_color = 'Yellow'
        efficiency_message = 'AI maximized coverage with available fleet'
    else:
        efficiency_status = 'Capacity Limited'
        efficiency_color = 'Red'
        efficiency_message = 'Fleet capacity insufficient - AI suggests additional buses'

    return render(request, 'allocation/allocation_results.html', {
        'allocations': optimized_routes,
        'total_students': total_passengers,
        'college_buses': total_college,
        'contract_buses': total_contract,
        'mini_buses': total_mini,
        'total_buses': total_buses,
        'total_capacity': total_capacity,
        'overall_efficiency': analysis.get('overall_efficiency', 0),
        'efficiency_status': efficiency_status,
        'efficiency_color': efficiency_color,
        'efficiency_message': efficiency_message,
        'fuel_cost': config.calculate_fuel_cost(total_buses),
        'recommendations': analysis.get('recommendations', []),
        'route_distance': config.route_distance,
        'fuel_efficiency': config.fuel_efficiency,
        'fuel_price': config.fuel_price,
        'available_college_buses': config.college_buses,
        'available_contract_buses': config.contract_buses,
        'available_mini_buses': config.mini_buses,
        'ai_powered': True,
        'fitness_score': analysis.get('fitness_score', 0),
        'coverage_percentage': analysis.get('coverage_percentage', 0),
        'capacity_deficit': analysis.get('capacity_deficit', 0),
        'config': config
    })

def clear_all(request):
    StudentRequest.objects.all().delete()
    BusAllocation.objects.all().delete()
    return redirect("home")
