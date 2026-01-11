"""
Genetic Algorithm for route optimization.

Optimizes the visiting order of delivery locations
to minimize a multi-objective cost function.

Uses:
- CostFunction (distance, fuel, CO₂, delay)
"""

import random
from typing import List
from optimization.cost_function import CostFunction


class GeneticAlgorithm:
    """
    Genetic Algorithm for route optimization.
    """

    def __init__(
        self,
        locations: List[str],
        distance_matrix: dict,
        cost_function: CostFunction,
        population_size: int = 50,
        generations: int = 100,
        crossover_rate: float = 0.8,
        mutation_rate: float = 0.2,
        elite_size: int = 2
    ):
        """
        Args:
            locations: List of delivery locations (excluding depot)
            distance_matrix: dict[(i, j)] -> distance in km
            cost_function: CostFunction instance
        """

        self.locations = locations
        self.distance_matrix = distance_matrix
        self.cost_function = cost_function

        self.population_size = population_size
        self.generations = generations
        self.crossover_rate = crossover_rate
        self.mutation_rate = mutation_rate
        self.elite_size = elite_size

        self.population = []

    # --------------------------------------------------
    # POPULATION INITIALIZATION
    # --------------------------------------------------

    def _create_individual(self) -> List[str]:
        """
        Create a random route (permutation of locations).
        """
        route = self.locations[:]
        random.shuffle(route)
        return route

    def _initialize_population(self):
        self.population = [
            self._create_individual()
            for _ in range(self.population_size)
        ]

    # --------------------------------------------------
    # FITNESS EVALUATION
    # --------------------------------------------------

    def _evaluate_route(self, route: List[str]) -> float:
        """
        Compute fitness (lower is better).
        """

        total_distance = 0.0

        # Compute total distance
        for i in range(len(route) - 1):
            total_distance += self.distance_matrix[
                (route[i], route[i + 1])
            ]

        metrics = {
            "distance": total_distance,
            "fuel": total_distance * 0.08,   # approx fuel (placeholder)
            "co2": total_distance * 0.18,     # approx CO₂
            "delay": total_distance * 1.5     # approx delay (minutes)
        }

        return self.cost_function.compute_cost(metrics)

    def _rank_population(self):
        """
        Rank population by fitness.
        """
        return sorted(
            self.population,
            key=lambda route: self._evaluate_route(route)
        )

    # --------------------------------------------------
    # SELECTION
    # --------------------------------------------------

    def _selection(self, ranked_population):
        """
        Tournament selection.
        """
        selected = []
        for _ in range(self.population_size):
            a, b = random.sample(ranked_population, 2)
            selected.append(a if self._evaluate_route(a) <
                            self._evaluate_route(b) else b)
        return selected

    # --------------------------------------------------
    # CROSSOVER
    # --------------------------------------------------

    def _crossover(self, parent1, parent2):
        """
        Ordered crossover (OX).
        """
        if random.random() > self.crossover_rate:
            return parent1[:]

        start, end = sorted(
            random.sample(range(len(parent1)), 2)
        )

        child = [None] * len(parent1)
        child[start:end] = parent1[start:end]

        fill = [x for x in parent2 if x not in child]
        idx = 0

        for i in range(len(child)):
            if child[i] is None:
                child[i] = fill[idx]
                idx += 1

        return child

    # --------------------------------------------------
    # MUTATION
    # --------------------------------------------------

    def _mutate(self, route):
        """
        Swap mutation.
        """
        if random.random() < self.mutation_rate:
            i, j = random.sample(range(len(route)), 2)
            route[i], route[j] = route[j], route[i]
        return route

    # --------------------------------------------------
    # EVOLUTION LOOP
    # --------------------------------------------------

    def run(self):
        """
        Run the Genetic Algorithm.
        """
        print("🚀 Starting Genetic Algorithm optimization...")

        self._initialize_population()

        for gen in range(self.generations):
            ranked = self._rank_population()

            # Elitism
            next_generation = ranked[:self.elite_size]

            selected = self._selection(ranked)

            while len(next_generation) < self.population_size:
                parent1, parent2 = random.sample(selected, 2)
                child = self._crossover(parent1, parent2)
                child = self._mutate(child)
                next_generation.append(child)

            self.population = next_generation

            if gen % 10 == 0:
                best_cost = self._evaluate_route(ranked[0])
                print(f"Generation {gen} | Best Cost: {best_cost:.4f}")

        best_route = self._rank_population()[0]
        best_cost = self._evaluate_route(best_route)

        print("✅ GA Optimization Complete")
        return best_route, best_cost
