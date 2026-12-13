"""Gene Expression Algorithm: routes for delivery vehicles."""
import math
import random

VEHICLES, CAPACITY = 4, 40
POP, GENERATIONS, PC, PM = 80, 200, 0.8, 0.3
SPEED, FUEL_PER_KM, DEPOT = 30, 0.15, (25, 25)   # km/h, litres

random.seed(1)
# each order: (x, y, load, due time in hours)
ORDERS = [(random.uniform(0, 50), random.uniform(0, 50), random.randint(2, 8),
           random.uniform(2, 8)) for _ in range(24)]


def express(chromosome):
    """Gene expression: turn a sequence of order numbers into vehicle routes."""
    routes, load = [[]], 0
    for gene in chromosome:
        if load + ORDERS[gene][2] > CAPACITY:
            routes.append([])
            load = 0
        routes[-1].append(gene)
        load += ORDERS[gene][2]
    return routes


def measure(chromosome):
    routes = express(chromosome)
    distance, late = 0, 0
    for route in routes:
        here, travelled = DEPOT, 0
        for gene in route:
            x, y, _, due = ORDERS[gene]
            travelled += math.dist(here, (x, y))
            late += travelled / SPEED > due
            here = (x, y)
        distance += travelled + math.dist(here, DEPOT)
    return distance, distance * FUEL_PER_KM, late, max(0, len(routes) - VEHICLES)


def cost(chromosome):
    distance, fuel, late, extra = measure(chromosome)
    return distance + fuel + 20 * late + 500 * extra


def select(population):
    return min(random.sample(population, 3), key=cost)


def crossover(a, b):
    """Order crossover: keep a slice of a, fill the rest in the order of b."""
    if random.random() > PC:
        return a[:]
    i, j = sorted(random.sample(range(len(a)), 2))
    rest = [g for g in b if g not in a[i:j]]
    return rest[:i] + a[i:j] + rest[i:]


def mutate(c):
    if random.random() < PM:
        i, j = sorted(random.sample(range(len(c)), 2))
        c[i:j + 1] = c[i:j + 1][::-1]            # reverse a segment
    return c


population = [random.sample(range(len(ORDERS)), len(ORDERS)) for _ in range(POP)]
best = min(population, key=cost)
print(f"Initial cost: {cost(best):.1f}")

for gen in range(1, GENERATIONS + 1):
    population = [best[:]] + [mutate(crossover(select(population), select(population)))
                              for _ in range(POP - 1)]
    best = min(population, key=cost)
    if gen % 40 == 0:
        print(f"Generation {gen:3}: cost = {cost(best):.1f}")

print()
for number, route in enumerate(express(best), 1):
    stops = " -> ".join(f"O{g + 1}" for g in route)
    print(f"Vehicle {number} (load {sum(ORDERS[g][2] for g in route)}/{CAPACITY}): "
          f"Depot -> {stops} -> Depot")
distance, fuel, late, _ = measure(best)
print(f"\nDistance = {distance:.1f} km, fuel = {fuel:.1f} L, "
      f"late orders = {late}, cost = {cost(best):.1f}")
assert sorted(best) == list(range(len(ORDERS)))
