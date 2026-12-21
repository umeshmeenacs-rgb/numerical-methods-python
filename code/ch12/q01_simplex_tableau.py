# Program 12.10: The simplex method with a tableau, step by step
# maximise 400x + 700y  s.t. 2x + 4y <= 100, x + y <= 35, 3x + 5y <= 150, x, y >= 0
import numpy as np

names = ["x", "y", "s1", "s2", "s3"]
T = np.array([[2., 4., 1., 0., 0., 100.],
              [1., 1., 0., 1., 0., 35.],
              [3., 5., 0., 0., 1., 150.],
              [-400., -700., 0., 0., 0., 0.]])      # last row: -objective
basis = [2, 3, 4]

def show(T, basis):
    print("basis  " + "".join(f"{n:>8}" for n in names) + "       rhs")
    for i, b in enumerate(basis):
        print(f"{names[b]:5s}  " + "".join(f"{v:8.2f}" for v in T[i, :-1]) + f"{T[i, -1]:10.2f}")
    print("z      " + "".join(f"{v:8.2f}" for v in T[-1, :-1]) + f"{T[-1, -1]:10.2f}\n")

show(T, basis)
while T[-1, :-1].min() < 0:
    col = int(np.argmin(T[-1, :-1]))                         # entering variable: most negative
    ratios = [T[i, -1] / T[i, col] if T[i, col] > 0 else np.inf for i in range(3)]
    row = int(np.argmin(ratios))                             # leaving variable: minimum ratio
    print(f"enter {names[col]}, leave {names[basis[row]]} (ratios {np.round(ratios, 2)})")
    T[row] /= T[row, col]
    for i in range(4):
        if i != row:
            T[i] -= T[i, col] * T[row]
    basis[row] = col
    show(T, basis)
print("optimum: " + ", ".join(f"{names[b]} = {T[i, -1]:.2f}" for i, b in enumerate(basis)), f"| profit = {T[-1, -1]:.0f}")
