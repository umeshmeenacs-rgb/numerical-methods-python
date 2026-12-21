import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import least_squares
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE

rng = np.random.default_rng(4)
x = np.linspace(0, 5, 25); y1 = 1 + 0.8*x + rng.normal(0, 0.3, 25); y2 = 0.5 + 0.25*x**2 + rng.normal(0, 0.3, 25)
F, axs = plt.subplots(2, 2, figsize=(6.4, 4.4))
for j, (yy, t) in enumerate([(y1, "straight-line data"), (y2, "curved data")]):
    p = np.polyfit(x, yy, 1)
    axs[0, j].plot(x, yy, "o", ms=3, color=ORANGE); axs[0, j].plot(x, np.polyval(p, x), color=BLUE); axs[0, j].set_title(f"line fitted to {t}", fontsize=9)
    axs[1, j].axhline(0, color=GRAY, lw=0.8); axs[1, j].plot(x, yy - np.polyval(p, x), "o", ms=3, color=RED)
    axs[1, j].set_title("residuals: " + ("random, good" if j == 0 else "a U-shaped pattern, bad"), fontsize=9)
F.tight_layout(); save(F, "ch08_residual_patterns")

x = np.array([1., 2, 3, 4, 5, 6]); y = np.array([2.1, 3.9, 6.2, 7.8, 10.5, 11.6]); s = np.array([0.1, .1, .1, .1, 1, 1])
F, ax = fig(5.0, 3.0); xx = np.linspace(0.5, 6.5, 10)
ax.errorbar(x, y, yerr=s, fmt="o", color="black", ms=4, capsize=3, label="data $\\pm\\sigma$")
ax.plot(xx, np.polyval(np.polyfit(x, y, 1), xx), color=ORANGE, label="ordinary"); ax.plot(xx, np.polyval(np.polyfit(x, y, 1, w=1/s), xx), "--", color=BLUE, label="weighted")
ax.legend(fontsize=8); ax.set_xlabel("$x$"); ax.set_ylabel("$y$")
save(F, "ch08_weighted")

x = np.arange(1., 11); y = 2 + 0.5*x + np.array([0.1, -0.2, 0.15, -0.1, 0.05, -0.15, 0.2, -0.05, 0.1, -0.1]); y[7] = 12
cl = np.polyfit(x, y, 1); cr = least_squares(lambda c: c[1] + c[0]*x - y, x0=cl, loss="soft_l1", f_scale=0.3).x
F, ax = fig(5.0, 3.0)
ax.plot(x, y, "o", color="black", ms=4); ax.plot(x[7], y[7], "o", color=RED, ms=8, mfc="none"); ax.text(8.2, 11.6, "bad reading", color=RED, fontsize=8)
ax.plot(x, np.polyval(cl, x), color=ORANGE, label="least squares (pulled up)"); ax.plot(x, cr[1] + cr[0]*x, "--", color=BLUE, label="robust fit")
ax.legend(fontsize=8); ax.set_xlabel("$x$"); ax.set_ylabel("$y$")
save(F, "ch08_robust")

m = np.arange(12.); T = np.array([15.2, 18.1, 23.6, 29.4, 33.8, 34.1, 31.0, 29.9, 29.2, 26.0, 20.7, 16.3])
A = np.column_stack([np.ones(12), np.cos(2*np.pi*m/12), np.sin(2*np.pi*m/12)]); c = np.linalg.lstsq(A, T, rcond=None)[0]
mm = np.linspace(-0.5, 11.5, 200)
F, ax = fig(5.2, 2.8)
ax.plot(m, T, "o", color=ORANGE, label="monthly data"); ax.plot(mm, c[0] + c[1]*np.cos(2*np.pi*mm/12) + c[2]*np.sin(2*np.pi*mm/12), color=BLUE, label="fitted annual cycle")
ax.set_xticks(range(12)); ax.set_xticklabels(["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]); ax.set_ylabel(r"$^\circ$C"); ax.legend(fontsize=8)
save(F, "ch08_periodic")

x = np.array([1., 2, 3, 4, 5]); y = np.array([2.98, 4.26, 5.21, 6.10, 6.80]); xx = np.linspace(0.8, 5.2, 100)
def r2(yh): return 1 - ((y - yh)**2).sum()/((y - y.mean())**2).sum()
F, axs = plt.subplots(1, 4, figsize=(6.8, 2.0), sharey=True)
p1 = np.polyfit(x, y, 1); p2 = np.polyfit(x, y, 2); be, ae = np.polyfit(x, np.log(y), 1); bp, ap = np.polyfit(np.log(x), np.log(y), 1)
models = [("line", lambda t: np.polyval(p1, t)), ("parabola", lambda t: np.polyval(p2, t)), ("exponential", lambda t: np.exp(ae)*np.exp(be*t)), ("power", lambda t: np.exp(ap)*t**bp)]
for ax, (nm, fn) in zip(axs, models):
    ax.plot(x, y, "o", color="black", ms=3); ax.plot(xx, fn(xx), color=BLUE); ax.set_title(f"{nm}\n$R^2={r2(fn(x)):.4f}$", fontsize=8); ax.tick_params(labelsize=7)
F.tight_layout(); save(F, "ch08_models")
