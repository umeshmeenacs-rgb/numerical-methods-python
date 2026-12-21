import math
import numpy as np
import matplotlib.pyplot as plt
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE, COLORS

x0 = 1.0; f = np.exp; xx = np.linspace(0.2, 2.1, 200)
F, ax = fig(5.2, 3.1)
ax.plot(xx, f(xx), color="black", lw=1.6, label="$e^x$")
for h, c in zip([0.9, 0.5, 0.25], COLORS):
    s = (f(x0+h) - f(x0))/h; ax.plot(xx, f(x0) + s*(xx - x0), color=c, lw=1, label=f"secant, $h={h}$: slope {s:.3f}"); ax.plot(x0+h, f(x0+h), "o", color=c, ms=4)
ax.plot(xx, f(x0) + math.e*(xx - x0), "--", color=RED, lw=1.5, label=f"tangent: slope $e={math.e:.3f}$")
ax.plot(x0, f(x0), "ko"); ax.set_ylim(0, 8.5); ax.legend(fontsize=7.5, loc="upper left"); ax.set_xlabel("$x$")
save(F, "ch09_secant_to_tangent")

g = lambda x: np.exp(-x*x); xx = np.linspace(0, 1, 200); n = 4; h = 0.25
F, axs = plt.subplots(1, 2, figsize=(6.4, 2.5), sharey=True)
for ax, t in zip(axs, ["midpoint rule", "trapezoidal rule"]):
    ax.plot(xx, g(xx), color=BLUE, lw=1.6); ax.set_title(t, fontsize=9); ax.set_xlabel("$x$")
for i in range(n):
    a = i*h; m = a + h/2
    axs[0].fill([a, a, a+h, a+h], [0, g(m), g(m), 0], color=GREEN, alpha=0.3, ec=GREEN); axs[0].plot(m, g(m), "o", color=GREEN, ms=3)
    axs[1].fill([a, a, a+h, a+h], [0, g(a), g(a+h), 0], color=ORANGE, alpha=0.3, ec=ORANGE)
F.tight_layout(); save(F, "ch09_midpoint")

F, ax = fig(5.2, 3.0)
for n in range(1, 7):
    t, w = np.polynomial.legendre.leggauss(n)
    ax.scatter(t, [n]*n, s=200*w, color=COLORS[(n-1) % 6], alpha=0.8)
ax.set_yticks(range(1, 7)); ax.set_ylabel("number of points $n$"); ax.set_xlabel("node position on $[-1,1]$ (dot area = weight)")
ax.set_xlim(-1.1, 1.1)
save(F, "ch09_gauss_nodes")

xs = []
def adapt(a, b, fa, fm, fb, whole, tol):
    m = (a+b)/2; lm = math.sqrt((a+m)/2); rm = math.sqrt((m+b)/2)
    L = (m-a)/6*(fa + 4*lm + fm); R = (b-m)/6*(fm + 4*rm + fb)
    if abs(L + R - whole) < 15*tol: xs.extend([a, b]); return
    adapt(a, m, fa, lm, fm, L, tol/2); adapt(m, b, fm, rm, fb, R, tol/2)
adapt(0, 1, 0, math.sqrt(0.5), 1, 1/6*(0 + 4*math.sqrt(0.5) + 1), 1e-6)
F, ax = fig(5.2, 2.7); xx = np.linspace(0, 1, 400)
ax.plot(xx, np.sqrt(xx), color=BLUE); pts = sorted(set(xs))
ax.vlines(pts, 0, np.sqrt(pts), color=ORANGE, lw=0.7); ax.set_xlabel("$x$"); ax.set_ylabel(r"$\sqrt{x}$")
ax.set_title(f"adaptive Simpson, tol $10^{{-6}}$: {len(pts)-1} intervals, crowded near $x=0$", fontsize=9)
save(F, "ch09_adaptive")

rng = np.random.default_rng(11); N = np.logspace(2, 6.5, 30).astype(int); err = []
for n in N:
    e = [abs(4*np.mean(rng.random(n)**2 + rng.random(n)**2 <= 1) - np.pi) for _ in range(20)]
    err.append(np.mean(e))
F, ax = fig(5.0, 2.9)
ax.loglog(N, err, "o", ms=3, label="average error (20 runs)"); ax.loglog(N, 1.3/np.sqrt(N), "--", color=GRAY, label=r"$\propto 1/\sqrt{N}$")
ax.set_xlabel("number of random points $N$"); ax.set_ylabel(r"error in $\pi$"); ax.legend(fontsize=8)
save(F, "ch09_mc_conv")
