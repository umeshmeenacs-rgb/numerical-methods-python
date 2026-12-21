# Program 9.10: Applications - distance from speed data, and scipy.integrate.quad
import numpy as np
from scipy import integrate

# Speed of a car (m/s) read every 5 s from its speedometer (illustrative data)
t = np.arange(0, 61, 5, dtype=float)
v = np.array([0, 6.2, 11.5, 15.8, 19.0, 21.4, 22.6, 23.0, 22.1, 19.5, 14.2, 7.6, 0.0])
print(f"Distance (trapezoidal) = {integrate.trapezoid(v, x=t):.1f} m")
print(f"Distance (Simpson)     = {integrate.simpson(v, x=t):.1f} m")
a = np.gradient(v, t)
print("Acceleration (m/s^2) by central differences:", np.round(a[:5], 3), "...")

# A professional adaptive integrator
val, err = integrate.quad(lambda x: np.exp(-x**2), 0, np.inf)
print(f"\nquad: integral of exp(-x^2) on [0, inf) = {val:.12f} (estimated error {err:.1e})")
print(f"exact sqrt(pi)/2                       = {np.sqrt(np.pi) / 2:.12f}")
