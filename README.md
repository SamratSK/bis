# Bio Inspired Systems Lab (23CS5BSBIS)

Seven nature-inspired optimization algorithms in Python, each applied to a small problem.

| # | Algorithm | Application | Code | Output |
|---|---|---|---|---|
| 1 | Genetic Algorithm | Packing a bag (knapsack) | [code](01_genetic_algorithm.py) | [output](outputs/01_genetic_algorithm.txt) |
| 2 | Particle Swarm Optimization | Warehouse placement | [code](02_particle_swarm.py) | [output](outputs/02_particle_swarm.txt) |
| 3 | Ant Colony Optimization | Delivery round trip (TSP) | [code](03_ant_colony.py) | [output](outputs/03_ant_colony.txt) |
| 4 | Cuckoo Search | Convergence analysis | [code](04_cuckoo_search.py) | [output](outputs/04_cuckoo_search.txt) |
| 5 | Grey Wolf Optimizer | SVM hyperparameter tuning | [code](05_grey_wolf.py) | [output](outputs/05_grey_wolf.txt) |
| 6 | Parallel Cellular Algorithm | Traffic signal timing | [code](06_parallel_cellular.py) | [output](outputs/06_parallel_cellular.txt) |
| 7 | Gene Expression Algorithm | Vehicle route planning | [code](07_gene_expression.py) | [output](outputs/07_gene_expression.txt) |

## Run

```bash
pip install -r requirements.txt   # needed only for programs 4 and 5
python 01_genetic_algorithm.py
```

Program 4 also saves a graph:

![Cuckoo Search convergence](outputs/convergence.png)
