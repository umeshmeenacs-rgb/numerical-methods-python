# Program 10.14: Stability functions R(z) for y' = lambda y, z = h lambda
# One step multiplies y by R(z); the method is stable when |R(z)| <= 1.
import numpy as np

R = {
    "Euler":          lambda z: 1 + z,
    "Heun (RK2)":     lambda z: 1 + z + z**2 / 2,
    "RK4":            lambda z: 1 + z + z**2 / 2 + z**3 / 6 + z**4 / 24,
    "backward Euler": lambda z: 1 / (1 - z),
}
for name, r in R.items():
    # largest step on the negative real axis that stays stable
    zs = -np.linspace(0, 6, 60001)
    ok = np.abs(r(zs)) <= 1 + 1e-12
    if ok.all():
        print(f"{name:15s}: stable for every z < 0 (A-stable)")
    else:
        limit = zs[np.argmax(~ok) - 1]
        print(f"{name:15s}: stable on the negative real axis for -{abs(limit):.3f} <= z <= 0")
