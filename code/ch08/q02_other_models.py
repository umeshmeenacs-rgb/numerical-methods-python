# Program 8.10: Two more linearisable models
import numpy as np

# (a) y = a + b/x : a straight line in (1/x, y)
x = np.array([1., 2., 4., 5., 8., 10.])
y = np.array([7.9, 5.1, 3.6, 3.3, 2.8, 2.6])
b, a = np.polyfit(1 / x, y, 1)
print(f"(a) y = {a:.4f} + {b:.4f}/x")

# (b) Saturation (Michaelis-Menten) y = Vmax x / (K + x):  1/y = 1/Vmax + (K/Vmax)(1/x)
s = np.array([0.5, 1.0, 2.0, 4.0, 8.0])          # substrate concentration
v = np.array([1.48, 2.36, 3.29, 4.05, 4.58])     # reaction rate (illustrative data)
slope, inter = np.polyfit(1 / s, 1 / v, 1)
Vmax, K = 1 / inter, slope / inter
print(f"(b) Vmax = {Vmax:.4f}, K = {K:.4f}")
from scipy.optimize import curve_fit
p, _ = curve_fit(lambda s, Vm, K: Vm * s / (K + s), s, v, p0=[Vmax, K])
print(f"    nonlinear least squares: Vmax = {p[0]:.4f}, K = {p[1]:.4f}")
