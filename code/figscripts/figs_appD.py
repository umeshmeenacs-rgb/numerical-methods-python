import numpy as np
import matplotlib.pyplot as plt
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE, COLORS

rng = np.random.default_rng(1)
N = 2000; x, y = rng.random(N), rng.random(N); ins = x**2 + y**2 <= 1
F, axs = plt.subplots(1, 2, figsize=(6.2, 3.0))
axs[0].scatter(x[ins], y[ins], s=2, color=BLUE, label="inside", rasterized=True); axs[0].scatter(x[~ins], y[~ins], s=2, color=ORANGE, label="outside", rasterized=True)
t = np.linspace(0, np.pi/2, 200); axs[0].plot(np.cos(t), np.sin(t), "k", lw=1.2); axs[0].set_aspect("equal")
axs[0].set_title(f"{N} darts: $\\pi\\approx${4*ins.mean():.3f}", fontsize=9); axs[0].legend(fontsize=7, loc="lower left", markerscale=3)
M = 100000; xx, yy = rng.random(M), rng.random(M); run = 4*np.cumsum(xx**2 + yy**2 <= 1)/np.arange(1, M+1)
n = np.arange(1, M+1)
idx = np.unique(np.logspace(0, np.log10(M), 1500).astype(int)) - 1; n, run = n[idx], run[idx]
axs[1].semilogx(n, run, color=BLUE, lw=0.8, rasterized=True); axs[1].axhline(np.pi, color="k", lw=0.8)
axs[1].fill_between(n, np.pi - 2*1.64/np.sqrt(n), np.pi + 2*1.64/np.sqrt(n), color=GRAY, alpha=0.25, label="$\\pm 2\\sigma/\\sqrt{N}$")
axs[1].set_ylim(2.6, 3.7); axs[1].set_xlabel("number of darts $N$"); axs[1].legend(fontsize=7); axs[1].set_title("running estimate", fontsize=9)
F.tight_layout(); save(F, "appD_darts")

rng = np.random.default_rng(2); f = lambda x: np.exp(-x**2); exact = 0.746824132812427
F, ax = fig(5.4, 3.0)
for Nn, c in zip([100, 1000, 10000], COLORS):
    est = f(rng.random((3000, Nn))).mean(axis=1)
    ax.hist(est, bins=60, density=True, alpha=0.55, color=c, label=f"$N={Nn}$")
ax.axvline(exact, color="k", lw=1); ax.set_xlabel("Monte Carlo estimate of $\\int_0^1 e^{-x^2}dx$"); ax.set_ylabel("frequency"); ax.legend(fontsize=8)
save(F, "appD_hist")

rng = np.random.default_rng(4); steps = rng.choice([-1, 1], size=(200, 1000)); pos = np.cumsum(steps, axis=1); k = np.arange(1, 1001)
F, ax = fig(5.4, 3.0)
for i in range(12): ax.plot(k, pos[i], lw=0.7, color=COLORS[i % len(COLORS)], alpha=0.8)
ax.plot(k, np.sqrt(k), "k--", lw=1.4, label="$\\pm\\sqrt{n}$"); ax.plot(k, -np.sqrt(k), "k--", lw=1.4)
ax.plot(k, 2*np.sqrt(k), ":", color=GRAY, lw=1.2, label="$\\pm2\\sqrt{n}$"); ax.plot(k, -2*np.sqrt(k), ":", color=GRAY, lw=1.2)
ax.set_xlabel("step $n$"); ax.set_ylabel("position"); ax.legend(fontsize=8, loc="upper left"); save(F, "appD_walk")

rng = np.random.default_rng(5)
F, ax = fig(5.4, 3.0)
for yl in range(0, 5): ax.axhline(yl, color="k", lw=1)
for _ in range(40):
    cx, cy, th = rng.uniform(0.3, 5.7), rng.uniform(0.2, 3.8), rng.uniform(0, np.pi)
    dx, dy = 0.5*np.cos(th), 0.5*np.sin(th); y0, y1 = cy - dy, cy + dy
    cross = np.floor(min(y0, y1)) != np.floor(max(y0, y1))
    ax.plot([cx - dx, cx + dx], [y0, y1], color=RED if cross else BLUE, lw=1.6)
ax.set_xlim(0, 6); ax.set_ylim(-0.3, 4.3); ax.set_xticks([]); ax.set_yticks([]); ax.set_title("red: needle crosses a line (probability $2/\\pi$)", fontsize=9)
save(F, "appD_buffon")

rng = np.random.default_rng(6)
F, ax = fig(5.6, 3.0)
for s, c in zip([1.0, 1.6, 1.9], [GREEN, ORANGE, RED]):
    n = 3000; arr = np.cumsum(rng.exponential(2.0, n)); ser = rng.exponential(s, n)
    fin = np.empty(n); free = 0.0
    for i in range(n): st = max(arr[i], free); fin[i] = st + ser[i]; free = fin[i]
    tt = np.linspace(0, 2000, 2000); q = np.searchsorted(arr, tt) - np.searchsorted(np.sort(fin), tt)
    ax.plot(tt, q, color=c, lw=0.8, label=f"utilisation {s/2:.2f}")
ax.set_xlabel("time (minutes)"); ax.set_ylabel("people in the bank"); ax.legend(fontsize=8, loc="upper left"); save(F, "appD_queue")

Nn = 2.0**np.arange(2, 21)
F, ax = fig(5.2, 3.0)
ax.loglog(Nn, 1/np.sqrt(Nn), label="Monte Carlo, any dimension: $N^{-1/2}$")
for d, c in zip([1, 2, 4, 8], [GREEN, ORANGE, RED, PURPLE]):
    ax.loglog(Nn, Nn**(-2/d), "--", color=c, label=f"trapezoidal grid, $d={d}$: $N^{{-2/{d}}}$")
ax.set_xlabel("number of function evaluations $N$"); ax.set_ylabel("error (order of)"); ax.legend(fontsize=7); save(F, "appD_dims")
