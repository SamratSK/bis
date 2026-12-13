"""Parallel Cellular Algorithm: traffic signal timings for a 3x3 road grid."""
import random
from concurrent.futures import ThreadPoolExecutor

SIZE, STEPS, CYCLE, SATURATION = 3, 50, 60, 1.0  # seconds, vehicles/second

random.seed(1)
CELLS = [(r, c) for r in range(SIZE) for c in range(SIZE)]
# arriving vehicles per second on the North-South and East-West roads
FLOW = {cell: (random.uniform(0.1, 0.45), random.uniform(0.1, 0.45))
        for cell in CELLS}


def wait_time(cell, ns_green):
    """Average delay per vehicle at one signal, in seconds."""
    total = 0
    for flow, green in zip(FLOW[cell], (ns_green, CYCLE - ns_green)):
        red = CYCLE - green
        delay = red ** 2 / (2 * CYCLE * (1 - flow / SATURATION))
        overflow = max(0, flow * CYCLE - SATURATION * green)
        total += flow * (delay + 10 * overflow)
    return total / sum(FLOW[cell])


def neighbours(r, c):
    near = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
    return [n for n in near if n in FLOW]


def update(cell, grid, seed):
    """New state of one cell, using only the old grid."""
    rng = random.Random(seed)
    best_near = min(neighbours(*cell), key=lambda n: wait_time(n, grid[n]))
    candidates = [grid[cell],
                  (grid[cell] + grid[best_near]) / 2 + rng.uniform(-4, 4),
                  grid[cell] + rng.uniform(-4, 4)]
    candidates = [min(50, max(10, g)) for g in candidates]
    return min(candidates, key=lambda g: wait_time(cell, g))


def average(grid):
    return sum(wait_time(cell, grid[cell]) for cell in CELLS) / len(CELLS)


grid = {cell: random.uniform(10, 50) for cell in CELLS}
initial = average(grid)
print(f"Initial average wait: {initial:.2f} s")

with ThreadPoolExecutor() as pool:
    for step in range(1, STEPS + 1):
        seeds = [random.random() for _ in CELLS]
        new = pool.map(update, CELLS, [grid] * len(CELLS), seeds)
        grid = dict(zip(CELLS, new))             # all cells change together
        if step in (10, 25, 50):
            print(f"Step {step}: average wait = {average(grid):.2f} s")

print("\nBest green timings (North-South / East-West):")
for cell in CELLS:
    print(f"Node {cell}: {grid[cell]:.0f}s / {CYCLE - grid[cell]:.0f}s")
print(f"\nAverage wait cut from {initial:.2f} s to {average(grid):.2f} s")
assert average(grid) < initial
