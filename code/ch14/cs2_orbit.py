# Case study 2: A satellite orbit - why the choice of method matters over long times
#   r'' = -GM r / |r|^3 in units where GM = 1; circular orbit of radius 1 has period 2 pi
import numpy as np

def accel(p):
    return -p / np.linalg.norm(p)**3

def energy(p, v):
    return 0.5 * v @ v - 1 / np.linalg.norm(p)

def run(method, h, orbits=10):
    p, v = np.array([1.0, 0.0]), np.array([0.0, 1.0])
    for _ in range(int(round(orbits * 2 * np.pi / h))):
        if method == "Euler":
            p, v = p + h * v, v + h * accel(p)
        elif method == "RK4":
            def F(s): return np.r_[s[2:], accel(s[:2])]
            s = np.r_[p, v]
            k1 = F(s); k2 = F(s + h/2 * k1); k3 = F(s + h/2 * k2); k4 = F(s + h * k3)
            s = s + h/6 * (k1 + 2*k2 + 2*k3 + k4); p, v = s[:2], s[2:]
        else:  # velocity Verlet (symplectic)
            v_half = v + h/2 * accel(p); p = p + h * v_half; v = v_half + h/2 * accel(p)
    return p, v

E0 = energy(np.array([1.0, 0]), np.array([0, 1.0]))
for m in ["Euler", "RK4", "Verlet"]:
    p, v = run(m, 0.05)
    print(f"{m:6s}: after 10 orbits radius = {np.linalg.norm(p):.6f}, energy drift = {energy(p, v) - E0:+.2e}")
