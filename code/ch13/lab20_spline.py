# Lab 20: natural cubic spline
from scipy.interpolate import CubicSpline
cs = CubicSpline([1, 2, 3, 4], [1, 5, 11, 8], bc_type="natural")
print(f"y(1.5) = {float(cs(1.5)):.4f}, y(3.5) = {float(cs(3.5)):.4f}")
