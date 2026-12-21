# Program D.3: Where Monte Carlo wins - integrals in many dimensions
# Volume of the unit ball in d dimensions, exact value pi^(d/2)/Gamma(d/2+1)
import numpy as np
from math import gamma, pi

rng = np.random.default_rng(3)
N = 1_000_000
print(" d   exact volume   MC estimate   rel. error   grid points needed (10 per axis)")
for d in [2, 3, 5, 8, 10]:
    pts = rng.uniform(-1, 1, size=(N, d))
    est = 2**d * np.mean(np.sum(pts**2, axis=1) <= 1)
    exact = pi**(d / 2) / gamma(d / 2 + 1)
    print(f"{d:2d}   {exact:12.5f}   {est:11.5f}   {abs(est - exact) / exact:10.4f}   {10**d:.0e}")
