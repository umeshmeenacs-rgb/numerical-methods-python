# Program 8.1: Least-squares straight line y = a + b x from the normal equations
import numpy as np

x = np.array([1., 2., 3., 4., 5., 6.])
y = np.array([2.4, 3.1, 4.8, 5.2, 6.9, 7.3])
n = len(x)
Sx, Sy, Sxx, Sxy = x.sum(), y.sum(), (x * x).sum(), (x * y).sum()
print(f"n = {n}, sum x = {Sx}, sum y = {Sy:.1f}, sum x^2 = {Sxx}, sum xy = {Sxy:.1f}")
# Normal equations:  n a + Sx b = Sy ;  Sx a + Sxx b = Sxy
b = (n * Sxy - Sx * Sy) / (n * Sxx - Sx**2)
a = (Sy - b * Sx) / n
print(f"Best line: y = {a:.4f} + {b:.4f} x")
residuals = y - (a + b * x)
print("Residuals:", np.round(residuals, 4), " sum =", round(residuals.sum(), 12))
print("Sum of squared residuals:", round((residuals**2).sum(), 4))
print("np.polyfit (degree 1) gives slope, intercept =", np.round(np.polyfit(x, y, 1), 4))
