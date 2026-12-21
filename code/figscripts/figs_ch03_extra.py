import numpy as np
import matplotlib.pyplot as plt
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE

f = lambda x: x**3 - 2*x - 5; df = lambda x: 3*x**2 - 2; r = 2.0945514815423265

# bisection 4 panels
F, axs = plt.subplots(2, 2, figsize=(6.4, 4.8))
a, b = 2.0, 3.0
for k, ax in enumerate(axs.flat):
    pad = (b - a)*0.15; x = np.linspace(a - pad, b + pad, 200)
    ax.plot(x, f(x), color=BLUE); ax.axhline(0, color="black", lw=0.7)
    c = (a + b)/2
    ax.axvspan(a, b, color=ORANGE, alpha=0.12)
    ax.plot([a, b], [f(a), f(b)], "o", color=ORANGE, ms=4); ax.plot(c, f(c), "s", color=RED, ms=5)
    ax.plot(r, 0, "*", color=GREEN, ms=8)
    ax.set_title(f"step {k+1}: $[{a:.4g}, {b:.4g}]$, $c={c:.5g}$, $f(c){'>' if f(c) > 0 else '<'}0$", fontsize=8.5)
    if f(a)*f(c) < 0: b = c
    else: a = c
F.tight_layout(); save(F, "ch03_bisect_steps")

# newton zoom panels
F, axs = plt.subplots(1, 3, figsize=(6.6, 2.5))
xk = 3.0
for k, ax in enumerate(axs):
    x1 = xk - f(xk)/df(xk); w = abs(xk - r)*1.4 + 1e-9
    x = np.linspace(r - w, r + w, 200)
    ax.plot(x, f(x), color=BLUE); ax.axhline(0, color="black", lw=0.7)
    t = np.linspace(min(x1, xk), max(x1, xk), 10); ax.plot(t, f(xk) + df(xk)*(t - xk), "--", color=ORANGE)
    ax.plot(xk, f(xk), "o", color=ORANGE, ms=4); ax.plot(x1, 0, "s", color=RED, ms=4); ax.plot(r, 0, "*", color=GREEN, ms=7)
    ax.set_title(f"$x_{k}={xk:.6g}\\to x_{k+1}={x1:.7g}$", fontsize=8); ax.tick_params(labelsize=7)
    xk = x1
F.tight_layout(); save(F, "ch03_newton_zoom")

# graphical location by intersections
F, axs = plt.subplots(1, 3, figsize=(6.6, 2.4))
x = np.linspace(0, 1.5, 200)
axs[0].plot(x, x, label="$y=x$"); axs[0].plot(x, np.cos(x), label="$y=\\cos x$"); axs[0].plot(0.739085, 0.739085, "o", color=RED)
axs[0].set_title("$x=\\cos x$", fontsize=9)
axs[1].plot(x, x, label="$y=x$"); axs[1].plot(x, np.exp(-x), label="$y=e^{-x}$"); axs[1].plot(0.567143, 0.567143, "o", color=RED)
axs[1].set_title("$x=e^{-x}$", fontsize=9)
x2 = np.linspace(0.1, 1.45, 200)
axs[2].plot(x2, np.tan(x2), label="$y=\\tan x$"); axs[2].plot(x2, 1/x2, label="$y=1/x$"); axs[2].plot(0.860334, 1/0.860334, "o", color=RED)
axs[2].set_ylim(0, 4); axs[2].set_title("$x\\tan x=1$", fontsize=9)
for ax in axs: ax.legend(fontsize=7); ax.tick_params(labelsize=7)
F.tight_layout(); save(F, "ch03_intersections")

# cobweb x = cos x
F, ax = fig(4.0, 3.6)
x = np.linspace(0.3, 1.1, 100); ax.plot(x, np.cos(x), color=BLUE, label="$y=\\cos x$"); ax.plot(x, x, color=GRAY, lw=1, label="$y=x$")
xk = 1.0
for k in range(12):
    y = np.cos(xk); ax.plot([xk, xk], [xk if k else 0.3, y], color=ORANGE, lw=0.9); ax.plot([xk, y], [y, y], color=ORANGE, lw=0.9); xk = y
ax.set_xlim(0.3, 1.1); ax.set_ylim(0.3, 1.1); ax.set_aspect("equal"); ax.legend(fontsize=8, loc="upper left")
ax.set_title("spiral cobweb: $g'(r)=-0.67<0$", fontsize=9)
save(F, "ch03_cobweb_cos")

# Newton basins
n = 600; x = np.linspace(-1.5, 1.5, n); Z = x[None, :] + 1j*x[:, None]
roots = np.array([1, np.exp(2j*np.pi/3), np.exp(-2j*np.pi/3)]); it = np.zeros(Z.shape)
for k in range(40):
    Z = Z - (Z**3 - 1)/(3*Z**2); it += (np.min(np.abs(Z[..., None] - roots), axis=2) > 1e-6)
which = np.argmin(np.abs(Z[..., None] - roots), axis=2)
from matplotlib.colors import ListedColormap
img = which + 0.0
F, ax = fig(4.2, 4.0)
ax.imshow(img, extent=[-1.5, 1.5, -1.5, 1.5], origin="lower", cmap=ListedColormap(["#9ecae1", "#fdae6b", "#a1d99b"]))
ax.imshow(np.log1p(it), extent=[-1.5, 1.5, -1.5, 1.5], origin="lower", cmap="Greys", alpha=0.35)
ax.plot(roots.real, roots.imag, "k*", ms=9); ax.grid(False); ax.set_xlabel("Re $z_0$"); ax.set_ylabel("Im $z_0$")
save(F, "ch03_basins")

# Muller parabola
F, ax = fig(5.0, 3.0)
xs = np.array([1.0, 2.0, 3.0]); p = np.polyfit(xs, f(xs), 2); x = np.linspace(0.8, 3.2, 200)
ax.plot(x, f(x), color=BLUE, label="$f(x)$"); ax.plot(x, np.polyval(p, x), "--", color=ORANGE, label="parabola through 3 points")
ax.plot(xs, f(xs), "o", color=ORANGE); ax.axhline(0, color="black", lw=0.7)
rr = [v for v in np.roots(p) if 1 < v.real < 3][0].real; ax.plot(rr, 0, "s", color=RED, label=f"next estimate {rr:.4f}")
ax.plot(r, 0, "*", color=GREEN, ms=9, label="root"); ax.legend(fontsize=8); ax.set_xlabel("$x$")
save(F, "ch03_muller")
