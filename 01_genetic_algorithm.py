"""Genetic Algorithm: pack a bag (0/1 knapsack) for the highest value."""
import random

# (name, weight in kg, value)
ITEMS = [("laptop", 3, 9), ("camera", 2, 7), ("book", 2, 3), ("bottle", 1, 4),
         ("jacket", 3, 5), ("tent", 6, 10), ("stove", 4, 6), ("torch", 1, 3),
         ("first aid kit", 2, 8), ("power bank", 1, 6)]
CAPACITY = 12
POP, GENERATIONS, PC, PM = 30, 50, 0.8, 0.05


def fitness(genes):
    weight = sum(w for g, (_, w, _) in zip(genes, ITEMS) if g)
    value = sum(v for g, (_, _, v) in zip(genes, ITEMS) if g)
    return value if weight <= CAPACITY else 0


def select(population):
    return max(random.sample(population, 3), key=fitness)  # tournament


def crossover(a, b):
    if random.random() < PC:
        cut = random.randrange(1, len(a))
        return a[:cut] + b[cut:], b[:cut] + a[cut:]
    return a[:], b[:]


def mutate(genes):
    return [1 - g if random.random() < PM else g for g in genes]


random.seed(1)
population = [[random.randint(0, 1) for _ in ITEMS] for _ in range(POP)]
best = max(population, key=fitness)

for gen in range(1, GENERATIONS + 1):
    children = []
    while len(children) < POP:
        for child in crossover(select(population), select(population)):
            children.append(mutate(child))
    population = children[:POP]
    best = max(population + [best], key=fitness)
    if gen == 1 or gen % 10 == 0:
        print(f"Generation {gen:2}: best value = {fitness(best)}")

packed = [(n, w) for g, (n, w, _) in zip(best, ITEMS) if g]
print("\nPack:", ", ".join(n for n, _ in packed))
print(f"Weight: {sum(w for _, w in packed)}/{CAPACITY} kg, value: {fitness(best)}")
assert fitness(best) > 0
