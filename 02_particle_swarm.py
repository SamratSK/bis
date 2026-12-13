"""Particle Swarm Optimization: place a warehouse closest to its customers."""
import math
import random

# (x km, y km, orders per day)
CUSTOMERS = [(2, 3, 10), (8, 1, 4), (9, 9, 6), (1, 8, 3), (5, 5, 2), (7, 4, 5)]
N, MAX_ITER, W, C1, C2 = 20, 100, 0.7, 1.5, 1.5
LOW, HIGH = 0, 10


def cost(p):
    """Total distance travelled per day if the warehouse is at p."""
    return sum(n * math.dist(p, (x, y)) for x, y, n in CUSTOMERS)


random.seed(1)
pos = [[random.uniform(LOW, HIGH) for _ in range(2)] for _ in range(N)]
vel = [[random.uniform(-1, 1) for _ in range(2)] for _ in range(N)]
pbest = [p[:] for p in pos]
gbest = min(pbest, key=cost)[:]

for it in range(1, MAX_ITER + 1):
    for i in range(N):
        for d in range(2):
            r1, r2 = random.random(), random.random()
            vel[i][d] = (W * vel[i][d]
                         + C1 * r1 * (pbest[i][d] - pos[i][d])
                         + C2 * r2 * (gbest[d] - pos[i][d]))
            pos[i][d] = min(HIGH, max(LOW, pos[i][d] + vel[i][d]))
        if cost(pos[i]) < cost(pbest[i]):
            pbest[i] = pos[i][:]
    gbest = min(pbest, key=cost)[:]
    if it == 1 or it % 20 == 0:
        print(f"Iteration {it:3}: position = ({gbest[0]:.3f}, {gbest[1]:.3f}), "
              f"cost = {cost(gbest):.3f}")

print(f"\nBest warehouse location: ({gbest[0]:.2f}, {gbest[1]:.2f}) km")
print(f"Total daily distance: {cost(gbest):.2f} km")
assert cost(gbest) <= min(cost((x, y)) for x, y, _ in CUSTOMERS) + 1e-3
