import random
from typing import List, Tuple, Dict

# AI-Powered Genetic Algorithm for Bus Allocation

class GeneticBusAllocator:
    def __init__(self, routes_data, fleet_config):
        self.routes_data = routes_data
        self.college_buses = fleet_config['college_buses']
        self.contract_buses = fleet_config['contract_buses'] 
        self.mini_buses = fleet_config['mini_buses']
        self.college_capacity = 50
        self.contract_capacity = 55
        self.mini_capacity = 20
        
        # GA Parameters
        self.population_size = 50
        self.generations = 100
        self.mutation_rate = 0.1
        self.elite_size = 10
        
    def create_chromosome(self) -> List[List[int]]:
        """Create a chromosome representing bus allocation for each route"""
        chromosome = []
        for route_name, route_data in self.routes_data.items():
            student_count = route_data['total']
            # Each gene: [college_buses, contract_buses, mini_buses] for this route
            gene = self.allocate_buses_for_route(student_count)
            chromosome.append(gene)
        return chromosome
    
    def allocate_buses_for_route(self, student_count: int) -> List[int]:
        """AI allocation for a single route"""
        # Start with 1 college bus (priority rule)
        college = 1
        remaining = max(0, student_count - self.college_capacity)
        
        # AI decides optimal combination for remaining students
        contract = 0
        mini = 0
        
        if remaining > 0:
            # Multiple strategies for AI to explore
            strategies = [
                # Strategy 1: Prefer contract buses
                self._strategy_contract_heavy(remaining),
                # Strategy 2: Prefer mini buses when efficient
                self._strategy_mini_efficient(remaining),
                # Strategy 3: Balanced approach
                self._strategy_balanced(remaining)
            ]
            
            # AI randomly selects strategy (exploration)
            contract, mini = random.choice(strategies)
        
        return [college, contract, mini]
    
    def _strategy_contract_heavy(self, remaining: int) -> Tuple[int, int]:
        """Strategy: Use contract buses primarily"""
        contract = min(remaining // self.contract_capacity + (1 if remaining % self.contract_capacity > 0 else 0), 
                      self.contract_buses)
        remaining_after_contract = max(0, remaining - contract * self.contract_capacity)
        mini = min(remaining_after_contract // self.mini_capacity + (1 if remaining_after_contract % self.mini_capacity > 0 else 0),
                  self.mini_buses)
        return contract, mini
    
    def _strategy_mini_efficient(self, remaining: int) -> Tuple[int, int]:
        """Strategy: Use mini buses when efficient"""
        if remaining <= self.mini_capacity:
            return 0, 1
        contract = remaining // self.contract_capacity
        remaining_after_contract = remaining - contract * self.contract_capacity
        mini = min(remaining_after_contract // self.mini_capacity + (1 if remaining_after_contract % self.mini_capacity > 0 else 0),
                  self.mini_buses)
        return contract, mini
    
    def _strategy_balanced(self, remaining: int) -> Tuple[int, int]:
        """Strategy: Balanced approach"""
        # Try to balance efficiency and capacity
        if remaining <= 30:  # Sweet spot for mini bus
            return 0, min(1, self.mini_buses)
        else:
            contract = min(1, self.contract_buses)
            remaining_after = max(0, remaining - self.contract_capacity)
            mini = min(remaining_after // self.mini_capacity + (1 if remaining_after % self.mini_capacity > 0 else 0),
                      self.mini_buses)
            return contract, mini
    
    def fitness(self, chromosome: List[List[int]]) -> float:
        """AI fitness function - multi-objective optimization"""
        total_efficiency = 0
        total_cost = 0
        total_buses_used = 0
        constraint_penalty = 0
        
        # Track fleet usage
        college_used = sum(gene[0] for gene in chromosome)
        contract_used = sum(gene[1] for gene in chromosome)
        mini_used = sum(gene[2] for gene in chromosome)
        
        # Constraint penalties (hard constraints)
        if college_used > self.college_buses:
            constraint_penalty += (college_used - self.college_buses) * 1000
        if contract_used > self.contract_buses:
            constraint_penalty += (contract_used - self.contract_buses) * 1000
        if mini_used > self.mini_buses:
            constraint_penalty += (mini_used - self.mini_buses) * 1000
        
        # Calculate efficiency and cost for each route
        for i, (route_name, route_data) in enumerate(self.routes_data.items()):
            student_count = route_data['total']
            gene = chromosome[i]
            
            # Calculate capacity and passengers
            total_capacity = (gene[0] * self.college_capacity + 
                            gene[1] * self.contract_capacity + 
                            gene[2] * self.mini_capacity)
            
            if total_capacity == 0:
                constraint_penalty += 10000  # Must have at least one bus
                continue
                
            # Efficiency calculation
            efficiency = min(student_count / total_capacity, 1.0) * 100
            total_efficiency += efficiency
            
            # Cost calculation (lower cost buses preferred)
            cost = gene[0] * 2 + gene[1] * 3 + gene[2] * 1  # Relative costs
            total_cost += cost
            
            total_buses_used += sum(gene)
            
            # Penalty for under-capacity (students left behind)
            if total_capacity < student_count:
                constraint_penalty += (student_count - total_capacity) * 100
        
        # Multi-objective fitness (maximize efficiency, minimize cost and buses)
        fitness_score = (total_efficiency * 10 - total_cost * 5 - total_buses_used * 2 - constraint_penalty)
        
        return fitness_score
    
    def crossover(self, parent1: List[List[int]], parent2: List[List[int]]) -> List[List[int]]:
        """AI crossover - combine good traits from parents"""
        child = []
        for i in range(len(parent1)):
            # Randomly inherit from either parent or create hybrid
            if random.random() < 0.5:
                child.append(parent1[i][:])
            else:
                child.append(parent2[i][:])
        return child
    
    def mutate(self, chromosome: List[List[int]]) -> List[List[int]]:
        """AI mutation - explore new solutions"""
        if random.random() < self.mutation_rate:
            # Randomly mutate one route's allocation
            route_idx = random.randint(0, len(chromosome) - 1)
            route_name = list(self.routes_data.keys())[route_idx]
            student_count = self.routes_data[route_name]['total']
            
            # Generate new allocation for this route
            chromosome[route_idx] = self.allocate_buses_for_route(student_count)
        
        return chromosome
    
    def evolve(self) -> Tuple[List[List[int]], float]:
        """Main AI evolution process"""
        # Initialize population
        population = [self.create_chromosome() for _ in range(self.population_size)]
        
        best_fitness = float('-inf')
        best_solution = None
        
        for generation in range(self.generations):
            # Evaluate fitness
            fitness_scores = [(chromosome, self.fitness(chromosome)) for chromosome in population]
            fitness_scores.sort(key=lambda x: x[1], reverse=True)
            
            # Track best solution
            if fitness_scores[0][1] > best_fitness:
                best_fitness = fitness_scores[0][1]
                best_solution = fitness_scores[0][0]
            
            # Selection - keep elite
            new_population = [chromosome for chromosome, _ in fitness_scores[:self.elite_size]]
            
            # Generate offspring
            while len(new_population) < self.population_size:
                # Tournament selection
                parent1 = self.tournament_selection(fitness_scores)
                parent2 = self.tournament_selection(fitness_scores)
                
                # Crossover and mutation
                child = self.crossover(parent1, parent2)
                child = self.mutate(child)
                
                new_population.append(child)
            
            population = new_population
        
        return best_solution, best_fitness
    
    def tournament_selection(self, fitness_scores: List[Tuple], tournament_size: int = 3):
        """AI tournament selection"""
        tournament = random.sample(fitness_scores, min(tournament_size, len(fitness_scores)))
        return max(tournament, key=lambda x: x[1])[0]
    
    def decode_solution(self, solution: List[List[int]]) -> Dict:
        """Convert AI solution to readable format"""
        result = {}
        for i, (route_name, route_data) in enumerate(self.routes_data.items()):
            gene = solution[i]
            result[route_name] = {
                'students': route_data['total'],
                'college_buses': gene[0],
                'contract_buses': gene[1], 
                'mini_buses': gene[2],
                'total_capacity': gene[0] * self.college_capacity + gene[1] * self.contract_capacity + gene[2] * self.mini_capacity,
                'efficiency': min(route_data['total'] / max(1, gene[0] * self.college_capacity + gene[1] * self.contract_capacity + gene[2] * self.mini_capacity), 1.0) * 100
            }
        return result