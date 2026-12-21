# Case study 1: Hitting a target with a ball that feels air resistance
#   x'' = -c v x',  y'' = -g - c v y',  v = sqrt(x'^2 + y'^2)
# Find the launch angles (speed 30 m/s) that land the ball 50 m away.
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

g, c, v0, target = 9.81, 0.01, 30.0, 50.0

def flight(angle_deg):
    th = np.radians(angle_deg)
    rhs = lambda t, u: [u[2], u[3], -c * np.hypot(u[2], u[3]) * u[2], -g - c * np.hypot(u[2], u[3]) * u[3]]
    ground = lambda t, u: u[1]
    ground.terminal, ground.direction = True, -1
    s = solve_ivp(rhs, [0, 20], [0, 0, v0 * np.cos(th), v0 * np.sin(th)], events=ground, max_step=0.01, rtol=1e-9)
    return s.y_events[0][0][0], s

for a in [15, 30, 40, 45, 60]:
    print(f"angle {a:2d} deg: range = {flight(a)[0]:6.2f} m  (no air: {v0**2 * np.sin(np.radians(2 * a)) / g:6.2f} m)")
low = brentq(lambda a: flight(a)[0] - target, 10, 40)
high = brentq(lambda a: flight(a)[0] - target, 41, 80)
print(f"angles that hit 50 m: {low:.3f} deg and {high:.3f} deg")
