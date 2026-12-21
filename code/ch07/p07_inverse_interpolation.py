# Program 7.7: Inverse interpolation - for which x is y = 0?
import numpy as np

def lagrange(x, y, xp):
    total = 0.0
    for i in range(len(x)):
        L = 1.0
        for j in range(len(x)):
            if j != i:
                L *= (xp - x[j]) / (x[i] - x[j])
        total += y[i] * L
    return total

# Table of f(x) = x^3 - 2x - 5 near its root
x = np.array([2.0, 2.05, 2.10, 2.15])
y = x**3 - 2*x - 5
print("y values:", np.round(y, 6))
root = lagrange(y, x, 0.0)          # swap the roles of x and y
print(f"x where y = 0 (inverse interpolation): {root:.8f}")
print("True root (Chapter 3)                : 2.09455148")
