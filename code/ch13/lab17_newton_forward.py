# Lab 17: Newton's forward and backward interpolation
import numpy as np
x = np.array([0., 1., 2., 3., 4.]); y = np.array([1., 7., 23., 55., 109.])
d = [y]
while len(d[-1]) > 1: d.append(np.diff(d[-1]))
def fwd(xp):
    p = (xp - x[0]); t, s = 1.0, d[0][0]
    for k in range(1, 5): t *= (p - k + 1) / k; s += t * d[k][0]
    return s
def bwd(xp):
    p = (xp - x[-1]); t, s = 1.0, d[0][-1]
    for k in range(1, 5): t *= (p + k - 1) / k; s += t * d[k][-1]
    return s
print(f"y(0.5) = {fwd(0.5):.4f}, y(3.5) = {bwd(3.5):.4f}")
