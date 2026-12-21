# Program 10.7: A second-order equation as a system - the simple pendulum
# theta'' = -(g/L) sin(theta)  ->  theta' = omega,  omega' = -(g/L) sin(theta)
import numpy as np
from scipy.integrate import solve_ivp

g, L = 9.81, 1.0
def rhs(t, u):
    theta, omega = u
    return [omega, -(g / L) * np.sin(theta)]

def rk4_system(f, t0, u0, h, n):
    t, u = t0, np.array(u0, float)
    for _ in range(n):
        k1 = np.array(f(t, u)); k2 = np.array(f(t + h/2, u + h/2*k1))
        k3 = np.array(f(t + h/2, u + h/2*k2)); k4 = np.array(f(t + h, u + h*k3))
        u = u + h / 6 * (k1 + 2*k2 + 2*k3 + k4); t += h
    return u

for deg in [10, 60, 120]:
    th0 = np.radians(deg)
    # Find the period: time of the first return to theta = theta0 (half period = first theta = -theta0)
    sol = solve_ivp(rhs, [0, 10], [th0, 0.0], events=lambda t, u: u[1], rtol=1e-10, atol=1e-12)
    T = 2 * sol.t_events[0][1] if len(sol.t_events[0]) > 1 else float("nan")
    print(f"amplitude {deg:3d} deg: period = {T:.4f} s  (small-angle formula 2 pi sqrt(L/g) = {2*np.pi*np.sqrt(L/g):.4f} s)")
u = rk4_system(rhs, 0.0, [np.radians(60), 0.0], 0.01, 100)
print(f"RK4 (h = 0.01) theta at t = 1 s for 60 deg start: {np.degrees(u[0]):.4f} deg")
