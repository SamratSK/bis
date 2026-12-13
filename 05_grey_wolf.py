"""Grey Wolf Optimizer: tune the SVM settings C and gamma."""
import random

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

N, MAX_ITER = 8, 10
LB, UB = [0.1, 0.001], [100.0, 1.0]              # bounds of C and gamma

X, y = load_breast_cancer(return_X_y=True)
X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.3,
                                                  random_state=1)
scaler = StandardScaler().fit(X_train)
X_train, X_val = scaler.transform(X_train), scaler.transform(X_val)


def loss(wolf):
    model = SVC(C=wolf[0], gamma=wolf[1]).fit(X_train, y_train)
    return 1 - model.score(X_val, y_val)


def leaders(wolves, old=()):
    """Alpha, beta and delta: the three best positions seen so far."""
    return sorted(list(old) + [(loss(w), w[:]) for w in wolves])[:3]


random.seed(1)
wolves = [[random.uniform(lo, hi) for lo, hi in zip(LB, UB)] for _ in range(N)]
top = leaders(wolves)

for t in range(MAX_ITER):
    a = 2 - t * (2 / MAX_ITER)                   # falls from 2 towards 0
    for wolf in wolves:
        for j in range(2):
            guesses = []
            for _, leader in top:
                A = 2 * a * random.random() - a
                C = 2 * random.random()
                D = abs(C * leader[j] - wolf[j])
                guesses.append(leader[j] - A * D)
            wolf[j] = min(UB[j], max(LB[j], sum(guesses) / 3))
    top = leaders(wolves, top)
    best_loss, (c, gamma) = top[0]
    print(f"Iteration {t + 1:2}: loss = {best_loss:.4f}, "
          f"accuracy = {100 * (1 - best_loss):.2f}%, C = {c:.2f}, gamma = {gamma:.4f}")

print(f"\nOptimal parameters: C = {c:.2f}, gamma = {gamma:.4f}")
print(f"Validation accuracy: {100 * (1 - best_loss):.2f}%")
assert best_loss < 0.1
