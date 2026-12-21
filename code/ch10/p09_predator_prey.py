# Program 10.10: Lotka-Volterra predator-prey model
import numpy as np
from scipy.integrate import solve_ivp

a, b, c, d = 1.0, 0.1, 1.5, 0.075    # prey growth, predation, predator death, conversion
def lv(t, u):
    x, y = u                          # prey (rabbits), predators (foxes)
    return [a * x - b * x * y, -c * y + d * x * y]

sol = solve_ivp(lv, [0, 15], [10, 5], max_step=0.01, rtol=1e-9)
x, y = sol.y
print(f"Prey oscillate between {x.min():.2f} and {x.max():.2f}")
print(f"Predators oscillate between {y.min():.2f} and {y.max():.2f}")
print(f"Equilibrium point: prey = c/d = {c / d:.1f}, predators = a/b = {a / b:.1f}")
