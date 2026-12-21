# Program 7.2: Newton's forward and backward difference interpolation
import math
import numpy as np

def newton_forward(x, y, xp):
    h = x[1] - x[0]
    p = (xp - x[0]) / h
    diffs = [np.array(y, float)]
    while len(diffs[-1]) > 1:
        diffs.append(np.diff(diffs[-1]))
    total, term = diffs[0][0], 1.0
    for k in range(1, len(x)):
        term *= (p - (k - 1)) / k            # p(p-1)...(p-k+1)/k!
        total += term * diffs[k][0]          # leading entries of the table
    return total, p

def newton_backward(x, y, xp):
    h = x[1] - x[0]
    p = (xp - x[-1]) / h
    diffs = [np.array(y, float)]
    while len(diffs[-1]) > 1:
        diffs.append(np.diff(diffs[-1]))
    total, term = diffs[0][-1], 1.0
    for k in range(1, len(x)):
        term *= (p + (k - 1)) / k            # p(p+1)...(p+k-1)/k!
        total += term * diffs[k][-1]         # last entries of the table
    return total, p

# Population of a town (thousands) at ten-year intervals (classic textbook data)
year = [1891, 1901, 1911, 1921, 1931]
pop = [46, 66, 81, 93, 101]
v, p = newton_forward(year, pop, 1895)
print(f"Forward : population in 1895 = {v:.4f} thousand  (p = {p})")
v, p = newton_backward(year, pop, 1925)
print(f"Backward: population in 1925 = {v:.4f} thousand  (p = {p})")
v, _ = newton_forward(year, pop, 1925)
print(f"Forward formula at 1925 gives the same polynomial: {v:.4f}")
