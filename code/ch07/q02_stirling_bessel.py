# Program 7.10: Stirling's and Bessel's central difference formulas
import numpy as np

x = np.array([20., 25., 30., 35., 40.])
y = np.array([49225., 48316., 47236., 45926., 44306.])
d = [y]
while len(d[-1]) > 1:
    d.append(np.diff(d[-1]))
# index the table about x0 = 30 (position 2)
i0, h = 2, 5.0
D1m, D1 = d[1][i0 - 1], d[1][i0]           # delta y_-1, delta y_0
D2m = d[2][i0 - 1]                          # delta^2 y_-1
D3m2, D3m = d[3][i0 - 2], d[3][i0 - 1]      # delta^3 y_-2, delta^3 y_-1
D4m2 = d[4][i0 - 2]                         # delta^4 y_-2

p = (28 - 30) / h
st = (y[i0] + p * (D1 + D1m) / 2 + p**2 / 2 * D2m
      + p * (p**2 - 1) / 6 * (D3m + D3m2) / 2 + p**2 * (p**2 - 1) / 24 * D4m2)
print(f"Stirling, x = 28 (p = {p}): y = {st:.4f}")

# Bessel between x0 = 30 and x1 = 35, at x = 32 (p = 0.4)
p = (32 - 30) / h
D2_0 = d[2][i0]
be = ((y[i0] + y[i0 + 1]) / 2 + (p - 0.5) * D1 + p * (p - 1) / 2 * (D2m + D2_0) / 2
      + (p - 0.5) * p * (p - 1) / 6 * D3m)
print(f"Bessel,   x = 32 (p = {p}): y = {be:.4f}")
from scipy.interpolate import BarycentricInterpolator
P = BarycentricInterpolator(x, y)
print(f"Full interpolating polynomial: y(28) = {float(P(28)):.4f}, y(32) = {float(P(32)):.4f}")
