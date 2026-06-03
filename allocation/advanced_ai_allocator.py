
import random
from typing import List, Tuple, Dict, Any

class AdvancedAIBusAllocator:
    def __init__(self, routes_data: Dict, fleet_config: Dict):
        self.routes_data = routes_data
        self.college_buses = fleet_config['college_buses']
        self.contract_buses = fleet_config['contract_buses']
        self.mini_buses = fleet_config['mini_buses']
        
        # Use inventories if available, else fall back to scalar
        # Inventory is list of capacities e.g. [60, 50, 50]
        self.college_inventory = sorted(fleet_config.get('college_inventory', [fleet_config.get('college_capacity', 50)] * self.college_buses), reverse=True)
        self.contract_inventory = sorted(fleet_config.get('contract_inventory', [fleet_config.get('contract_capacity', 55)] * self.contract_buses), reverse=True)
        self.mini_inventory = sorted(fleet_config.get('mini_inventory', [fleet_config.get('mini_capacity', 20)] * self.mini_buses), reverse=True)
        
        # Keep scalars for reference/legacy or estimation
        self.college_capacity = fleet_config.get('college_capacity', 50)
        self.contract_capacity = fleet_config.get('contract_capacity', 55)
        self.mini_capacity = fleet_config.get('mini_capacity', 20)
        
        # GA Parameters
        self.population_size = 50
        self.generations = 100
        self.mutation_rate = 0.1
        self.elite_size = 10

    def analyze_capacity_deficit(self) -> Tuple[int, List[str]]:
        """Analyze if the current fleet can handle all students"""
        total_students = sum(r['total'] for r in self.routes_data.values())
        max_capacity = (self.college_buses * self.college_capacity +
                       self.contract_buses * self.contract_capacity +
                       self.mini_buses * self.mini_capacity)
        
        deficit = max(0, total_students - max_capacity)
        suggestions = []
        
        if deficit > 0:
            remaining = deficit
            needed_contract = remaining // self.contract_capacity
            remaining %= self.contract_capacity
            
            if needed_contract > 0:
                suggestions.append(f"Add {needed_contract} Contract Bus(es)")
                
            if remaining > 0:
                if remaining <= self.mini_capacity:
                     suggestions.append("Add 1 Mini Bus")
                elif remaining <= self.college_capacity:
                     suggestions.append("Add 1 College Bus")
                else:
                     suggestions.append("Add 1 Contract Bus")
                     
        return deficit, suggestions

    def create_chromosome(self) -> List[List[int]]:
        """Create a chromosome representing bus allocation for each route"""
        chromosome = []
        for route_name, route_data in self.routes_data.items():
            student_count = route_data['total']
            # Each gene: [college_buses, contract_buses, mini_buses]
            gene = self.allocate_buses_for_route_heuristic(student_count)
            chromosome.append(gene)
        return chromosome

    def allocate_buses_for_route_heuristic(self, student_count: int) -> List[int]:
        """Heuristic allocation to start with reasonable solutions"""
        # Simple greedy approach for initialization
        college = 0
        contract = 0
        mini = 0
        
        remaining = student_count
        
        # Randomize preference slightly for diversity
        strategy = random.choice(['contract_first', 'college_first', 'balanced'])
        
        if strategy == 'contract_first':
            while remaining > 30 and contract < self.contract_buses: # heuristics
                 contract += 1
                 remaining -= self.contract_capacity
        elif strategy == 'college_first':
             while remaining > 30 and college < self.college_buses:
                 college += 1
                 remaining -= self.college_capacity
                 
        # Fill remainder
        if remaining > 0:
             # Just a simple random fill for the initial population
             if remaining > 40:
                  contract += 1
             elif remaining > 20:
                  college += 1
             else:
                  mini += 1
                  
        return [college, contract, mini]

    def fitness(self, chromosome: List[List[int]]) -> float:
        total_efficiency = 0
        total_cost = 0
        total_buses_used = 0
        constraint_penalty = 0
        
        # Track fleet usage
        college_total = sum(gene[0] for gene in chromosome)
        contract_total = sum(gene[1] for gene in chromosome)
        mini_total = sum(gene[2] for gene in chromosome)
        
        # Hard constraints on fleet size
        if college_total > self.college_buses:
            constraint_penalty += (college_total - self.college_buses) * 1000
        if contract_total > self.contract_buses:
            constraint_penalty += (contract_total - self.contract_buses) * 1000
        if mini_total > self.mini_buses:
            constraint_penalty += (mini_total - self.mini_buses) * 1000
            
        # Track actual buses used from inventory for this chromosome
        temp_college_inv = self.college_inventory.copy()
        temp_contract_inv = self.contract_inventory.copy()
        temp_mini_inv = self.mini_inventory.copy()

        # To ensure deterministic assignment for fitness, we sort routes by student count
        # and assign buses from largest capacity first.
        # This is a greedy approach to maximize capacity utilization for a given gene.
        
        # Create a list of (route_idx, student_count, gene) tuples
        routes_with_genes = []
        for i, (route_name, route_data) in enumerate(self.routes_data.items()):
            routes_with_genes.append((i, route_data['total'], chromosome[i]))
        
        # Sort routes by student count in descending order to prioritize larger routes
        # This helps in assigning larger capacity buses first if available
        routes_with_genes.sort(key=lambda x: x[1], reverse=True)

        # Initialize actual bus counts used for this chromosome
        actual_college_buses_used = 0
        actual_contract_buses_used = 0
        actual_mini_buses_used = 0

        # Store calculated capacities for each route
        calculated_route_capacities = {}

        for route_idx, student_count, gene in routes_with_genes:
            route_buses_assigned_capacities = []
            
            # Assign College Buses
            for _ in range(gene[0]):
                if temp_college_inv:
                    capacity = temp_college_inv.pop(0)
                    route_buses_assigned_capacities.append(capacity)
                    actual_college_buses_used += 1
                else:
                    # If no more buses of this type are available, penalize
                    constraint_penalty += 200 # Penalty for requesting more than available
            
            # Assign Contract Buses
            for _ in range(gene[1]):
                if temp_contract_inv:
                    capacity = temp_contract_inv.pop(0)
                    route_buses_assigned_capacities.append(capacity)
                    actual_contract_buses_used += 1
                else:
                    constraint_penalty += 200
            
            # Assign Mini Buses
            for _ in range(gene[2]):
                if temp_mini_inv:
                    capacity = temp_mini_inv.pop(0)
                    route_buses_assigned_capacities.append(capacity)
                    actual_mini_buses_used += 1
                else:
                    constraint_penalty += 200
            
            total_capacity_for_route = sum(route_buses_assigned_capacities)
            calculated_route_capacities[route_idx] = total_capacity_for_route

            # Now calculate fitness components for this route
            if total_capacity_for_route == 0:
                if student_count > 0:
                    constraint_penalty += 5000 # Leaving students stranded
                continue

            # Efficiency (how full are the buses)
            if total_capacity_for_route >= student_count:
                eff = (student_count / total_capacity_for_route) * 100
                total_efficiency += eff
            else:
                # Penalty for not picking up everyone
                left_behind = student_count - total_capacity_for_route
                constraint_penalty += left_behind * 50
                total_efficiency += 100 # Technically full, but penalized elsewhere
            
            # Cost (dummy weights: Contract > College > Mini)
            # Assuming Contract is most expensive per trip or similar, adjusted for capacity
            # Using weights from standard logic: Contract=3, College=2, Mini=1
            cost = gene[0] * 2 + gene[1] * 3 + gene[2] * 1
            total_cost += cost
            
            total_buses_used += sum(gene)

        fitness_score = (total_efficiency * 10 
                         - total_cost * 5 
                         - total_buses_used * 2 
                         - constraint_penalty)
        return fitness_score

    def crossover(self, parent1: List[List[int]], parent2: List[List[int]]) -> List[List[int]]:
        child = []
        for i in range(len(parent1)):
            if random.random() < 0.5:
                child.append(parent1[i][:])
            else:
                child.append(parent2[i][:])
        return child
        
    def mutate(self, chromosome: List[List[int]]) -> List[List[int]]:
        if random.random() < self.mutation_rate:
            idx = random.randint(0, len(chromosome) - 1)
            # Random mutation: add or remove a bus
            gene = chromosome[idx]
            bus_type = random.randint(0, 2) # 0:college, 1:contract, 2:mini
            change = random.choice([-1, 1])
            gene[bus_type] = max(0, gene[bus_type] + change)
            chromosome[idx] = gene
        return chromosome

    def tournament_selection(self, fitness_scores: List[Tuple], tournament_size: int = 3):
        tournament = random.sample(fitness_scores, min(tournament_size, len(fitness_scores)))
        return max(tournament, key=lambda x: x[1])[0]

    def evolve_with_constraints(self) -> Tuple[List[List[int]], float, Dict[str, Any]]:
        """
        Runs the Priority-Based Greedy AI Allocation.
        Priorities: College > Contract > Mini.
        Constraint: Max 10 standing students allowed per route.
        """
        # 1. Sort routes by student count descending to prioritize heavy routes
        # We need to map back to original indices for the final solution list
        sorted_routes = []
        for i, (route_name, route_data) in enumerate(self.routes_data.items()):
            sorted_routes.append({
                'index': i,
                'name': route_name,
                'total': route_data['total']
            })
        
        sorted_routes.sort(key=lambda x: x['total'], reverse=True)
        
        # 2. Initialize solution placeholder (list of [0,0,0])
        solution = [[0, 0, 0] for _ in range(len(self.routes_data))]
        
        # 3. Track available buses (counts)
        available_college = self.college_buses
        available_contract = self.contract_buses
        available_mini = self.mini_buses
        
        # 4. Inventory copies for capacity checking (optional but good for specific sizing if needed)
        # For this greedy count-based approach, we assume standard capacities for decision making
        # or we could pop from sorted inventory to be precise.
        # Let's simple-track counts, and let generate_analysis handle the exact capacity mapping later.
        # However, to check the "standing <= 10" rule, we need to know the capacity we are adding.
        # We will use the *average* or *next available* capacity.
        # To be precise, let's use the sorted inventories.
        temp_college_inv = self.college_inventory.copy() # Sorted desc
        temp_contract_inv = self.contract_inventory.copy()
        temp_mini_inv = self.mini_inventory.copy()

        for route in sorted_routes:
            route['current_capacity'] = 0
            route['college_assigned'] = 0
            route['contract_assigned'] = 0
            route['mini_assigned'] = 0

        # PASS: Fill student needs with Priority Logic (College > Best Fit)
        for route in sorted_routes:
            total_students = route['total']
            current_capacity = route['current_capacity']
            
            # While students are not covered (within standing limit)
            while (total_students - current_capacity) > 10:
                remaining = total_students - current_capacity
                
                # Check next available capacities
                next_mini_cap = temp_mini_inv[0] if temp_mini_inv else self.mini_capacity
                next_college_cap = temp_college_inv[0] if temp_college_inv else self.college_capacity
                next_contract_cap = temp_contract_inv[0] if temp_contract_inv else self.contract_capacity

                # Size-Based Decision:
                # Is it a "Small Load" (fits in Mini + Standing)?
                is_small_load = (remaining <= (next_mini_cap + 10))
                
                if is_small_load:
                    # PRIORITY FOR SMALL LOAD: Mini > College > Contract
                    if available_mini > 0:
                        cap = temp_mini_inv.pop(0) if temp_mini_inv else self.mini_capacity
                        current_capacity += cap
                        available_mini -= 1
                        route['mini_assigned'] += 1
                        continue
                    elif available_college > 0:
                        cap = temp_college_inv.pop(0) if temp_college_inv else self.college_capacity
                        current_capacity += cap
                        available_college -= 1
                        route['college_assigned'] += 1
                        continue
                    elif available_contract > 0:
                        cap = temp_contract_inv.pop(0) if temp_contract_inv else self.contract_capacity
                        current_capacity += cap
                        available_contract -= 1
                        route['contract_assigned'] += 1
                        continue
                else:
                    # PRIORITY FOR LARGE LOAD: College > Contract > Mini
                    if available_college > 0:
                        cap = temp_college_inv.pop(0) if temp_college_inv else self.college_capacity
                        current_capacity += cap
                        available_college -= 1
                        route['college_assigned'] += 1
                        continue
                    elif available_contract > 0:
                        cap = temp_contract_inv.pop(0) if temp_contract_inv else self.contract_capacity
                        current_capacity += cap
                        available_contract -= 1
                        route['contract_assigned'] += 1
                        continue
                    elif available_mini > 0:
                        cap = temp_mini_inv.pop(0) if temp_mini_inv else self.mini_capacity
                        current_capacity += cap
                        available_mini -= 1
                        route['mini_assigned'] += 1
                        continue
                
                # If no buses available in any category
                break
            
            # Store result for this route
            solution[route['index']] = [route['college_assigned'], route['contract_assigned'], route['mini_assigned']]

        # 5. Generate Analysis
        # Note: generate_analysis also sorts routes by total descending to consume inventory.
        # This matches our allocation order, so the specific capacities assigned (popped) will align.
        analysis = self.generate_analysis(solution)
        
        # Fitness is less relevant but we can return coverage % as 'fitness'
        fitness_score = analysis['coverage_percentage']
        
        return solution, fitness_score, analysis

    def generate_analysis(self, solution: List[List[int]]) -> Dict[str, Any]:
        total_students_covered = 0
        total_students_needed = sum(r['total'] for r in self.routes_data.values())
        total_capacity = 0
        total_fuel_cost = 0
        
        routes_analysis = {}
        
        college_used = 0
        contract_used = 0
        mini_used = 0

        total_efficiency_sum = 0
        
        # Re-simulate assignment to get details
        temp_college_inv = self.college_inventory.copy()
        temp_contract_inv = self.contract_inventory.copy()
        temp_mini_inv = self.mini_inventory.copy()
        
        # Sort routes same as in fitness for consistency
        routes_with_genes = []
        for i, (route_name, route_data) in enumerate(self.routes_data.items()):
            routes_with_genes.append((route_name, route_data, solution[i]))
        routes_with_genes.sort(key=lambda x: x[1]['total'], reverse=True)
        
        for route_name, route_data, gene in routes_with_genes:
            students = route_data['total']
            
            assigned_buses_details = []
            
            # Colleges
            for _ in range(gene[0]):
                cap = temp_college_inv.pop(0) if temp_college_inv else 0 # Should exist if valid solution
                if cap > 0: assigned_buses_details.append({'type': 'College Bus', 'capacity': cap})
                college_used += 1

            # Contracts
            for _ in range(gene[1]):
                cap = temp_contract_inv.pop(0) if temp_contract_inv else 0
                if cap > 0: assigned_buses_details.append({'type': 'Contract Bus', 'capacity': cap})
                contract_used += 1

            # Minis
            for _ in range(gene[2]):
                cap = temp_mini_inv.pop(0) if temp_mini_inv else 0
                if cap > 0: assigned_buses_details.append({'type': 'Mini Bus', 'capacity': cap})
                mini_used += 1
            
            cap = sum(b['capacity'] for b in assigned_buses_details)
            
            covered = min(students, cap)
            total_students_covered += covered
            total_capacity += cap

            # Dummy distance/fuel calc
            dist = 25.0 
            fuel_cost = (dist / 8.0) * 100.0 * sum(gene)
            total_fuel_cost += fuel_cost
            
            routes_analysis[route_name] = {
                'students_covered': covered,
                'students_needed': students,
                'students_left': max(0, students - cap),
                'buses': {
                    'college': gene[0],
                    'contract': gene[1],
                    'mini': gene[2],
                    'total': sum(gene),
                },
                'route_distance': dist,
                'fuel_cost': fuel_cost,
                'assigned_buses': assigned_buses_details # Add details for view
            }
            
            if cap > 0:
                total_efficiency_sum += (covered / cap) * 100
            elif students == 0:
                total_efficiency_sum += 100
        
        num_routes = len(self.routes_data)
        overall_efficiency = total_efficiency_sum / num_routes if num_routes > 0 else 0
        
        return {
            'total_students_covered': total_students_covered,
            'total_students_needed': total_students_needed,
            'coverage_percentage': (total_students_covered / total_students_needed * 100) if total_students_needed > 0 else 100,
            'overall_efficiency': overall_efficiency,
            'total_fuel_cost': total_fuel_cost,
            'avg_fuel_cost_per_route': total_fuel_cost / num_routes if num_routes > 0 else 0,
            'total_capacity': total_capacity,
            'routes': routes_analysis
        }
