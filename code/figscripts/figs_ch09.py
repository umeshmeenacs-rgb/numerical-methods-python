import math
import numpy as np
import matplotlib.pyplot as plt
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE

h = np.logspace(-15, -1, 200); x = 1.0
fw = np.abs((np.sin(x+h) - np.sin(x))/h - np.cos(x))
ce = np.abs((np.sin(x+h) - np.sin(x-h))/(2*h) - np.cos(x))
F, ax = fig(5.2, 3.0)
ax.loglog(h, np.maximum(fw, 1e-17), lw=1, label="forward difference")
ax.loglog(h, np.maximum(ce, 1e-17), lw=1, label="central difference")
ax.loglog(h, 0.42*h, "--", color=GRAY, lw=1); ax.loglog(h, 0.09*h**2, ":", color=GRAY, lw=1)
ax.text(1e-3, 1e-3, "$\\propto h$", color=GRAY); ax.text(1e-3, 3e-9, "$\\propto h^2$", color=GRAY)
ax.text(1e-14, 1e-2, "round-off\ndominates", fontsize=8); ax.text(3e-4, 1e-12, "truncation\ndominates", fontsize=8)
ax.set_xlabel("step size $h$"); ax.set_ylabel("error"); ax.set_ylim(1e-13, 1); ax.legend(fontsize=8, loc="lower left")
save(F, "ch09_stepsize")

f = lambda x: 1/(1+x**2); xs = np.linspace(0, 1, 300)
F, axs = plt.subplots(1, 2, figsize=(6.3, 2.6), sharey=True)
xn = np.linspace(0, 1, 5)
for ax, title in zip(axs, ["Trapezoidal rule", "Simpson's 1/3 rule"]):
    ax.plot(xs, f(xs), color=BLUE, lw=1.6); ax.plot(xn, f(xn), "o", color=RED, ms=4)
    ax.set_title(title, fontsize=9); ax.set_xlabel("$x$"); ax.set_ylim(0, 1.1)
for i in range(4):
    axs[0].fill([xn[i], xn[i], xn[i+1], xn[i+1]], [0, f(xn[i]), f(xn[i+1]), 0], color=ORANGE, alpha=0.3, ec=ORANGE)
for i in range(0, 4, 2):
    xx = np.linspace(xn[i], xn[i+2], 50); p = np.polyfit(xn[i:i+3], f(xn[i:i+3]), 2)
    axs[1].fill_between(xx, np.polyval(p, xx), color=GREEN, alpha=0.3); axs[1].plot(xx, np.polyval(p, xx), "--", color=GREEN, lw=1)
F.tight_layout(); save(F, "ch09_rules")

rng = np.random.default_rng(5); N = 2000; px, py = rng.random(N), rng.random(N); ins = px**2 + py**2 <= 1
F, ax = fig(3.3, 3.3)
ax.scatter(px[ins], py[ins], s=2, color=BLUE); ax.scatter(px[~ins], py[~ins], s=2, color=ORANGE)
t = np.linspace(0, np.pi/2, 100); ax.plot(np.cos(t), np.sin(t), color="black", lw=1)
ax.set_aspect("equal"); ax.set_title(f"$\\pi\\approx 4\\times{ins.sum()}/{N}={4*ins.sum()/N:.3f}$", fontsize=9)
save(F, "ch09_montecarlo")

def trap(n):
    x = np.linspace(0, math.pi, n+1); y = np.sin(x); hh = math.pi/n; return hh*(y[0]/2 + y[1:-1].sum() + y[-1]/2)
def simp(n):
    x = np.linspace(0, math.pi, n+1); y = np.sin(x); hh = math.pi/n; return hh/3*(y[0] + 4*y[1:-1:2].sum() + 2*y[2:-1:2].sum() + y[-1])
def gauss(n):
    t, w = np.polynomial.legendre.leggauss(n); return math.pi/2*(w*np.sin(math.pi/2*(t+1))).sum()
ns = np.array([2, 4, 8, 16, 32, 64, 128])
F, ax = fig(5.0, 3.0)
ax.loglog(ns, [abs(trap(n)-2) for n in ns], "o-", label="trapezoidal, $O(h^2)$")
ax.loglog(ns, [max(abs(simp(n)-2), 1e-16) for n in ns], "s-", label="Simpson, $O(h^4)$")
ax.loglog(ns[:4], [max(abs(gauss(n)-2), 1e-16) for n in ns[:4]], "^-", label="Gauss-Legendre ($n$ points)")
ax.set_xlabel("number of function evaluations"); ax.set_ylabel(r"error for $\int_0^\pi\sin x\,dx$"); ax.legend(fontsize=8)
save(F, "ch09_rule_errors")
