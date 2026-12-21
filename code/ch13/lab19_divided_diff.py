# Lab 19: Newton divided differences
import numpy as np
x = np.array([1., 2., 4., 7.]); y = np.array([22., 30., 82., 106.]); n = 4
c = y.copy()
for k in range(1, n):
    c[k:] = (c[k:] - c[k-1:-1]) / (x[k:] - x[:n-k])
p = c[-1]
for k in range(n - 2, -1, -1): p = p * (3 - x[k]) + c[k]
print("divided difference coefficients:", np.round(c, 4)); print(f"f(3) = {p:.4f}")
