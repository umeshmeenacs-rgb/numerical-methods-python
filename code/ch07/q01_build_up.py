# Program 7.9: Newton's forward formula built up one term at a time
import numpy as np
from math import factorial

year = np.array([1891., 1901., 1911., 1921., 1931.])
pop = np.array([46., 66., 81., 93., 101.])
d = [pop]
while len(d[-1]) > 1:
    d.append(np.diff(d[-1]))
p = (1895 - year[0]) / 10
total, term = d[0][0], 1.0
print(f"degree 0: {total:.4f}")
for k in range(1, 5):
    term *= (p - k + 1)
    contribution = term / factorial(k) * d[k][0]
    total += contribution
    print(f"degree {k}: adds {contribution:+.4f} -> {total:.4f}")
