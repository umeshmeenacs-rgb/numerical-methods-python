# Program 12.6: Constrained optimisation - the cheapest can holding 1 litre
# Minimise the surface area 2 pi r^2 + 2 pi r h subject to pi r^2 h = 1000 cm^3
import numpy as np
from scipy.optimize import minimize

area = lambda v: 2 * np.pi * v[0]**2 + 2 * np.pi * v[0] * v[1]
volume = {"type": "eq", "fun": lambda v: np.pi * v[0]**2 * v[1] - 1000}
res = minimize(area, x0=[5, 10], constraints=[volume], bounds=[(0.1, None), (0.1, None)], method="SLSQP")
r, h = res.x
print(f"radius = {r:.4f} cm, height = {h:.4f} cm, area = {res.fun:.2f} cm^2")
print(f"height / diameter = {h / (2 * r):.4f}  (theory: the best can is as tall as it is wide)")
print(f"exact radius (500/pi)^(1/3) = {(500 / np.pi)**(1/3):.4f} cm")
