import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import BarycentricInterpolator, CubicSpline, PchipInterpolator
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE

# Lagrange basis
xn = np.array([0., 1., 3.]); xx = np.linspace(-0.3, 3.3, 300)
F, ax = fig(5.2, 3.0)
for i, c in enumerate([BLUE, ORANGE, GREEN]):
    L = np.ones_like(xx)
    for j in range(3):
        if j != i: L *= (xx - xn[j])/(xn[i] - xn[j])
    ax.plot(xx, L, color=c, label=f"$L_{i}(x)$")
ax.plot(xn, [1, 1, 1], "o", color=RED); ax.plot(xn, [0, 0, 0], "o", color=GRAY, ms=4)
ax.axhline(0, color="black", lw=0.6); ax.set_xlabel("$x$"); ax.legend()
save(F, "ch07_lagrange_basis")

# Runge
f = lambda x: 1/(1 + 25*x**2); xx = np.linspace(-1, 1, 1000)
F, axs = plt.subplots(1, 2, figsize=(6.4, 2.8), sharey=True)
for ax, kind in zip(axs, ["equal", "cheb"]):
    ax.plot(xx, f(xx), color="black", lw=1.2, label="$f(x)$")
    for n, c in [(10, ORANGE), (14, BLUE)]:
        xn = np.linspace(-1, 1, n+1) if kind == "equal" else np.cos((2*np.arange(n+1)+1)*np.pi/(2*n+2))
        ax.plot(xx, BarycentricInterpolator(xn, f(xn))(xx), color=c, lw=1.1, label=f"$P_{{{n}}}$")
        ax.plot(xn, f(xn), "o", color=c, ms=3)
    ax.set_ylim(-1.2, 2.2); ax.set_xlabel("$x$")
    ax.set_title("equally spaced points" if kind == "equal" else "Chebyshev points", fontsize=9)
axs[0].legend(fontsize=8, loc="upper center")
F.tight_layout(); save(F, "ch07_runge")

# spline vs polynomial on data with a jump in slope
x = np.array([0, 1, 2, 3, 4, 5, 6, 7.]); y = np.array([0, 0, 0, 0.2, 1, 1, 1, 1.])
xx = np.linspace(0, 7, 400)
F, ax = fig(5.4, 3.0)
ax.plot(xx, BarycentricInterpolator(x, y)(xx), color=ORANGE, label="degree-7 polynomial")
ax.plot(xx, CubicSpline(x, y, bc_type="natural")(xx), color=BLUE, label="natural cubic spline")
ax.plot(xx, PchipInterpolator(x, y)(xx), "--", color=GREEN, label="PCHIP (shape-preserving)")
ax.plot(x, y, "o", color=RED, zorder=3)
ax.set_xlabel("$x$"); ax.legend(fontsize=8); ax.set_ylim(-0.5, 1.5)
save(F, "ch07_spline")
