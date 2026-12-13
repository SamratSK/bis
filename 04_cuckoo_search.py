"""Cuckoo Search: convergence analysis on benchmark functions."""
import math
import random
import statistics

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

N, PA, ALPHA, MAX_ITER, MAX_RUNS, DIM = 25, 0.25, 0.1, 500, 10, 5
LB, UB = -5.12, 5.12


def sphere(x):
    return sum(v * v for v in x)


def rastrigin(x):
    return sum(v * v - 10 * math.cos(2 * math.pi * v) + 10 for v in x)


def levy(beta=1.5):
    """One Levy-distributed step (Mantegna's method)."""
    sigma = (math.gamma(1 + beta) * math.sin(math.pi * beta / 2)
             / (math.gamma((1 + beta) / 2) * beta * 2 ** ((beta - 1) / 2))
             ) ** (1 / beta)
    return random.gauss(0, sigma) / abs(random.gauss(0, 1)) ** (1 / beta)


def clip(x):
    return [min(UB, max(LB, v)) for v in x]


def cuckoo_search(f):
    nests = [[random.uniform(LB, UB) for _ in range(DIM)] for _ in range(N)]
    fit = [f(x) for x in nests]
    best = min(nests, key=f)
    history = []
    for _ in range(MAX_ITER):
        for i in range(N):                       # Levy flights
            new = clip([v + ALPHA * levy() * (v - b + random.gauss(0, 1))
                        for v, b in zip(nests[i], best)])
            j = random.randrange(N)
            if f(new) < fit[j]:
                nests[j], fit[j] = new, f(new)
        worst = sorted(range(N), key=lambda i: fit[i])[-int(PA * N):]
        for i in worst:                          # abandon the worst nests
            nests[i] = [random.uniform(LB, UB) for _ in range(DIM)]
            fit[i] = f(nests[i])
        best = nests[fit.index(min(fit))]
        history.append(min(fit))
    return best, history


random.seed(1)
for f in (sphere, rastrigin):
    runs = [cuckoo_search(f) for _ in range(MAX_RUNS)]
    curve = [statistics.mean(h[i] for _, h in runs) for i in range(MAX_ITER)]
    finals = [h[-1] for _, h in runs]
    print(f"--- {f.__name__} ({DIM} dimensions, {MAX_RUNS} runs) ---")
    for it in (1, 100, 200, 300, 400, 500):
        print(f"Iteration {it:3}: mean best fitness = {curve[it - 1]:.3e}")
    print(f"Best = {min(finals):.3e}, mean = {statistics.mean(finals):.3e}, "
          f"std dev = {statistics.stdev(finals):.3e}\n")
    assert curve[-1] < curve[0]
    plt.semilogy(curve, label=f.__name__)

plt.xlabel("Iteration")
plt.ylabel("Mean best fitness (log scale)")
plt.title("Cuckoo Search convergence")
plt.legend()
plt.savefig("convergence.png", dpi=150)
print("Graph saved to convergence.png")
