import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize, rosen, rosen_der
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE, COLORS

f = lambda x: x**4 - 3*x**3 + 2; phi = (np.sqrt(5) - 1)/2
F, axs = plt.subplots(2, 2, figsize=(6.4, 4.4)); a, b = 0.0, 4.0
for k, ax in enumerate(axs.flat):
    c, d = b - phi*(b - a), a + phi*(b - a); pad = 0.1*(b - a); x = np.linspace(a - pad, b + pad, 200)
    ax.plot(x, f(x), color=BLUE); ax.axvspan(a, b, color=ORANGE, alpha=0.12)
    ax.plot([c, d], [f(c), f(d)], "s", color=RED, ms=5); ax.plot(2.25, f(2.25), "*", color=GREEN, ms=9)
    ax.set_title(f"step {k+1}: $[{a:.3f},{b:.3f}]$, keep {'left' if f(c) < f(d) else 'right'}", fontsize=8.5)
    if f(c) < f(d): b = d
    else: a = c
F.tight_layout(); save(F, "ch12_golden_steps")

X, Y = np.meshgrid(np.linspace(-1.6, 1.6, 300), np.linspace(-0.6, 1.6, 300)); Z = (1 - X)**2 + 100*(Y - X**2)**2
F, ax = fig(5.4, 3.6); ax.contour(X, Y, np.log10(Z + 1e-3), levels=20, colors=GRAY, linewidths=0.5)
for method, c, kw in [("Nelder-Mead", ORANGE, {}), ("BFGS", BLUE, {"jac": rosen_der})]:
    P = [np.array([-1.2, 1.0])]; minimize(rosen, P[0], method=method, callback=lambda xk: P.append(xk.copy()), **kw)
    P = np.array(P); ax.plot(P[:, 0], P[:, 1], "o-", ms=2.5, lw=1, color=c, label=f"{method} ({len(P)-1} iterations)")
v = np.array([-1.2, 1.0]); G = [v]
for k in range(3000): v = v - 0.0015*rosen_der(v); G.append(v)
G = np.array(G); ax.plot(G[::30, 0], G[::30, 1], "-", lw=1.2, color=GREEN, label="gradient descent (3000 steps)")
ax.plot(1, 1, "*", color=RED, ms=11); ax.legend(fontsize=7.5, loc="lower right"); ax.grid(False); ax.set_xlabel("$x$"); ax.set_ylabel("$y$")
ax.set_title("the Rosenbrock banana valley", fontsize=9)
save(F, "ch12_rosenbrock")

R, H = np.meshgrid(np.linspace(3, 9, 300), np.linspace(4, 20, 300)); A = 2*np.pi*R**2 + 2*np.pi*R*H
F, ax = fig(4.8, 3.4)
cs = ax.contour(R, H, A, levels=[450, 500, 553.6, 620, 700, 800], colors=GRAY, linewidths=0.7); ax.clabel(cs, fmt="%d", fontsize=7)
r = np.linspace(3, 9, 200); ax.plot(r, 1000/(np.pi*r**2), color=BLUE, lw=2, label=r"constraint $\pi r^2h=1000$")
r0 = (500/np.pi)**(1/3); ax.plot(r0, 2*r0, "*", color=RED, ms=11, label="optimum: contour touches constraint")
ax.set_ylim(4, 20); ax.set_xlabel("radius $r$ (cm)"); ax.set_ylabel("height $h$ (cm)"); ax.legend(fontsize=7.5)
save(F, "ch12_lagrange")

rng = np.random.default_rng(0); x = rng.uniform(0, 10, 200); y = 3 + 2*x + rng.normal(0, 1, 200)
Aa, Bb = np.meshgrid(np.linspace(-1, 6, 200), np.linspace(0.8, 3.2, 200))
L = ((Aa[..., None] + Bb[..., None]*x - y)**2).mean(axis=2)
F, ax = fig(5.2, 3.2); ax.contour(Aa, Bb, np.log(L), levels=18, colors=GRAY, linewidths=0.5)
a = b = 0.0; P = [(a, b)]
for s in range(1, 3001):
    i = rng.integers(200); e = a + b*x[i] - y[i]; lr = 0.01/(1 + s/300); a, b = a - lr*e, b - lr*e*x[i]; P.append((a, b))
P = np.array(P); ax.plot(P[:, 0], P[:, 1], lw=0.6, color=ORANGE, label="stochastic GD (one point per step)")
a = b = 0.0; Q = [(a, b)]
for s in range(400):
    e = a + b*x - y; a, b = a - 0.01*2*e.mean(), b - 0.01*2*(e*x).mean(); Q.append((a, b))
Q = np.array(Q); ax.plot(Q[:, 0], Q[:, 1], lw=1.5, color=BLUE, label="full gradient descent")
ax.plot(*np.polyfit(x, y, 1)[::-1], "*", color=RED, ms=11); ax.set_xlim(-1, 6); ax.set_ylim(0.8, 3.2)
ax.set_xlabel("intercept $a$"); ax.set_ylabel("slope $b$"); ax.legend(fontsize=7.5); ax.grid(False)
save(F, "ch12_sgd")

X, Y = np.meshgrid(np.linspace(-5.12, 5.12, 400), np.linspace(-5.12, 5.12, 400))
Z = 20 + X**2 + Y**2 - 10*(np.cos(2*np.pi*X) + np.cos(2*np.pi*Y))
F, ax = fig(4.2, 3.6); im = ax.imshow(Z, extent=[-5.12, 5.12, -5.12, 5.12], origin="lower", cmap="viridis")
ax.plot(0, 0, "*", color=RED, ms=11); F.colorbar(im, ax=ax); ax.grid(False); ax.set_title("Rastrigin function: many local minima", fontsize=9)
save(F, "ch12_rastrigin")
