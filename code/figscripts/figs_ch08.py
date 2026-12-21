import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY

x = np.array([1., 2., 3., 4., 5., 6.]); y = np.array([2.4, 3.1, 4.8, 5.2, 6.9, 7.3])
a, b = 1.32, 1.0371428571428571
F, ax = fig(5.0, 3.0)
xx = np.linspace(0.5, 6.5, 10); ax.plot(xx, a + b*xx, color=BLUE, label=f"$y={a:.2f}+{b:.4f}x$")
for xi, yi in zip(x, y): ax.plot([xi, xi], [yi, a + b*xi], color=RED, lw=1)
ax.plot(x, y, "o", color=ORANGE, label="data"); ax.set_xlabel("$x$"); ax.set_ylabel("$y$")
ax.text(4.1, 3.0, "red segments: residuals\n(sum of squares minimised)", fontsize=8, color=RED); ax.legend()
save(F, "ch08_line_fit")

t = np.arange(6.); N = np.array([32., 47., 65., 92., 132., 190.])
B, A = np.polyfit(t, np.log(N), 1)
F, axs = plt.subplots(1, 2, figsize=(6.2, 2.7))
tt = np.linspace(0, 5, 100)
axs[0].plot(t, N, "o", color=ORANGE); axs[0].plot(tt, np.exp(A)*np.exp(B*tt), color=BLUE)
axs[0].set_xlabel("$t$ (hours)"); axs[0].set_ylabel("$N$"); axs[0].set_title("data and $N=ae^{bt}$", fontsize=9)
axs[1].plot(t, np.log(N), "o", color=ORANGE); axs[1].plot(tt, A + B*tt, color=BLUE)
axs[1].set_xlabel("$t$ (hours)"); axs[1].set_ylabel(r"$\ln N$"); axs[1].set_title("after taking logs: a straight line", fontsize=9)
F.tight_layout(); save(F, "ch08_exp_fit")

rng = np.random.default_rng(3); f = lambda x: np.sin(2*np.pi*x)
xt = np.linspace(0, 1, 12); yt = f(xt) + rng.normal(0, 0.2, 12)
F, axs = plt.subplots(1, 2, figsize=(6.4, 2.8))
xx = np.linspace(0, 1, 400)
axs[0].plot(xx, f(xx), color=GRAY, lw=1, label="true curve")
for d, c in [(1, ORANGE), (3, BLUE), (11, RED)]:
    p = np.polynomial.Polynomial.fit(xt, yt, d); axs[0].plot(xx, p(xx), color=c, lw=1.2, label=f"degree {d}")
axs[0].plot(xt, yt, "o", color="black", ms=3.5); axs[0].set_ylim(-2, 2); axs[0].legend(fontsize=7); axs[0].set_xlabel("$x$")
xs = rng.uniform(0, 1, 200); ys = f(xs) + rng.normal(0, 0.2, 200)
rng2 = np.random.default_rng(3); yt = f(xt) + rng2.normal(0, 0.2, 12); xs = rng2.uniform(0, 1, 200); ys = f(xs) + rng2.normal(0, 0.2, 200)
ds = np.arange(0, 12); tr, te = [], []
for d in ds:
    p = np.polynomial.Polynomial.fit(xt, yt, d)
    tr.append(np.sqrt(np.mean((p(xt)-yt)**2))); te.append(np.sqrt(np.mean((p(xs)-ys)**2)))
axs[1].semilogy(ds, np.maximum(tr, 1e-3), "o-", label="training error"); axs[1].semilogy(ds, te, "s-", label="test error")
axs[1].set_xlabel("polynomial degree"); axs[1].set_ylabel("RMSE"); axs[1].legend(fontsize=8)
F.tight_layout(); save(F, "ch08_overfit")

def logistic(t, K, r, t0): return K/(1+np.exp(-r*(t-t0)))
rng = np.random.default_rng(11); t = np.arange(0, 21.); N = logistic(t, 1000, 0.6, 10) + rng.normal(0, 20, t.size)
p, _ = curve_fit(logistic, t, N, p0=[N.max(), 0.5, 10])
F, ax = fig(5.0, 2.9); tt = np.linspace(0, 20, 300)
ax.plot(t, N, "o", color=ORANGE, ms=4, label="noisy data"); ax.plot(tt, logistic(tt, *p), color=BLUE, label="fitted logistic curve")
ax.set_xlabel("$t$"); ax.set_ylabel("$N$"); ax.legend()
save(F, "ch08_logistic")
