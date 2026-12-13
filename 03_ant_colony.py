"""Ant Colony Optimization: shortest delivery round trip (TSP)."""
import math
import random

# delivery stops on a map, in km
STOPS = {"Depot": (0, 0), "A": (2, 6), "B": (5, 8), "C": (9, 7), "D": (10, 3),
         "E": (7, 1), "F": (4, 3), "G": (1, 3)}
ANTS, MAX_ITER, ALPHA, BETA, RHO, Q = 10, 50, 1, 2, 0.5, 100
names = list(STOPS)


def dist(a, b):
    return math.dist(STOPS[a], STOPS[b])


def length(tour):
    return sum(dist(tour[i - 1], tour[i]) for i in range(len(tour)))


def build_tour():
    tour = ["Depot"]
    while len(tour) < len(names):
        here = tour[-1]
        choices = [s for s in names if s not in tour]
        weights = [pheromone[here, s] ** ALPHA * (1 / dist(here, s)) ** BETA
                   for s in choices]
        tour.append(random.choices(choices, weights)[0])
    return tour


random.seed(1)
pheromone = {(a, b): 1.0 for a in names for b in names}
best = None

for it in range(1, MAX_ITER + 1):
    tours = [build_tour() for _ in range(ANTS)]
    best = min(tours + ([best] if best else []), key=length)
    for edge in pheromone:                       # evaporation
        pheromone[edge] *= 1 - RHO
    for tour in tours:                           # deposit
        for i in range(len(tour)):
            a, b = tour[i - 1], tour[i]
            pheromone[a, b] += Q / length(tour)
            pheromone[b, a] += Q / length(tour)
    if it == 1 or it % 10 == 0:
        print(f"Iteration {it:2}: shortest = {length(best):.2f} km")

print("\nBest route:", " -> ".join(best + ["Depot"]))
print(f"Minimum distance: {length(best):.2f} km")
assert sorted(best) == sorted(names)
