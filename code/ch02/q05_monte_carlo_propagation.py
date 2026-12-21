# Program 2.13: Checking the error formula by simulation
# Volume of a sphere with r = 10.0 cm known to within 0.05 cm.
import numpy as np

rng = np.random.default_rng(0)
r = rng.uniform(10.0 - 0.05, 10.0 + 0.05, 200_000)
V = 4 / 3 * np.pi * r**3
V0 = 4 / 3 * np.pi * 10.0**3
print(f"Nominal volume       : {V0:.2f} cm^3")
print(f"Largest deviation    : {np.max(np.abs(V - V0)):.2f} cm^3  (first-order bound 62.83; the r^2 and r^3 terms add a little)")
print(f"Standard deviation   : {V.std():.2f} cm^3  (typical error is much smaller than the bound)")
