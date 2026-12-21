# Program 7.14: Bilinear interpolation in a two-way table
# Saturated steam pressure-like table (illustrative values): rows = temperature, columns = altitude
import numpy as np
from scipy.interpolate import RegularGridInterpolator

T = np.array([100., 110.])           # temperature
a = np.array([0., 1000.])            # altitude (m)
V = np.array([[50.0, 46.2],          # value at (T, a)
              [56.0, 51.8]])
Tq, aq = 104., 400.
s, t = (Tq - T[0]) / (T[1] - T[0]), (aq - a[0]) / (a[1] - a[0])
v = (1 - s) * (1 - t) * V[0, 0] + s * (1 - t) * V[1, 0] + (1 - s) * t * V[0, 1] + s * t * V[1, 1]
print(f"s = {s}, t = {t}")
print(f"bilinear value at T = {Tq}, a = {aq}: {v:.4f}")
print("RegularGridInterpolator:", round(float(RegularGridInterpolator((T, a), V)([Tq, aq])[0]), 4))
