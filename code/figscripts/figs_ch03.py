import numpy as np
from style import fig, save, BLUE, ORANGE, GREEN, RED, PURPLE, GRAY
import matplotlib.pyplot as plt

f = lambda x: x**3 - 2*x - 5
df = lambda x: 3*x**2 - 2
r = 2.0945514815423265

# 1. the function
x = np.linspace(-2.5, 3, 400)
F, ax = fig(5.4, 3.0)
ax.plot(x, f(x), label=r"$f(x)=x^3-2x-5$")
ax.axhline(0, color="black", lw=0.8)
ax.plot([r], [0], "o", color=RED, label=f"root $\\approx {r:.4f}$")
ax.set_xlabel("$x$"); ax.set_ylabel("$f(x)$"); ax.legend()
save(F, "ch03_fx")

# 2. bisection brackets
F, ax = fig(5.6, 3.4)
x = np.linspace(1.95, 3.05, 300)
ax.plot(x, f(x), color=BLUE)
ax.axhline(0, color="black", lw=0.8)
a, b = 2.0, 3.0
for k in range(5):
    y = -4 - 1.6 * k
    ax.plot([a, b], [y, y], "-|", color=ORANGE, lw=2, ms=8)
    ax.text(3.08, y, f"step {k}: $[{a:.4g},\\,{b:.4g}]$", va="center", fontsize=8.5)
    c = (a + b) / 2
    if f(a) * f(c) < 0: b = c
    else: a = c
ax.plot([r], [0], "o", color=RED)
ax.set_xlim(1.95, 3.75); ax.set_ylim(-11.5, 17); ax.set_xlabel("$x$")
save(F, "ch03_bisection")

# 3. Newton tangents from x0 = 3
F, ax = fig(5.4, 3.2)
x = np.linspace(1.9, 3.1, 300)
ax.plot(x, f(x), color=BLUE, label="$f(x)$")
ax.axhline(0, color="black", lw=0.8)
xk = 3.0
for k in range(3):
    x1 = xk - f(xk) / df(xk)
    t = np.linspace(x1 - 0.05, xk + 0.05, 10)
    ax.plot(t, f(xk) + df(xk) * (t - xk), "--", color=ORANGE, lw=1.2)
    ax.plot([xk, xk], [0, f(xk)], ":", color=GRAY, lw=1)
    ax.plot(xk, f(xk), "o", color=ORANGE, ms=4)
    ax.annotate(f"$x_{k}$", (xk, 0), xytext=(xk, -2.2), ha="center", fontsize=9)
    xk = x1
ax.annotate(f"$x_3$", (xk, 0), xytext=(xk - 0.04, 1.2), ha="center", fontsize=9)
ax.set_xlabel("$x$"); ax.set_ylim(-3, 17)
save(F, "ch03_newton")

# 4. regula falsi vs secant
F, axs = plt.subplots(1, 2, figsize=(6.2, 2.8), sharey=True)
for ax, title in zip(axs, ["Regula falsi", "Secant"]):
    x = np.linspace(1.95, 3.05, 300)
    ax.plot(x, f(x), color=BLUE); ax.axhline(0, color="black", lw=0.8)
    ax.set_title(title); ax.set_xlabel("$x$")
a, b = 2.0, 3.0
for k in range(3):
    c = (a * f(b) - b * f(a)) / (f(b) - f(a))
    axs[0].plot([a, b], [f(a), f(b)], "--", color=ORANGE, lw=1.1)
    axs[0].plot(c, 0, "o", color=ORANGE, ms=4)
    if f(a) * f(c) < 0: b = c
    else: a = c
x0, x1 = 2.0, 3.0
for k in range(3):
    x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
    t = np.array([min(x0, x1, x2), max(x0, x1, x2)])
    s = (f(x1) - f(x0)) / (x1 - x0)
    axs[1].plot(t, f(x1) + s * (t - x1), "--", color=GREEN, lw=1.1)
    axs[1].plot(x2, 0, "o", color=GREEN, ms=4)
    x0, x1 = x1, x2
axs[0].set_ylabel("$f(x)$")
F.tight_layout()
save(F, "ch03_chords")

# 5. cobweb diagrams
F, axs = plt.subplots(1, 2, figsize=(6.2, 3.0))
for ax, g, lim, title in [(axs[0], lambda x: (2*x + 5)**(1/3), (1.6, 2.4), r"$g(x)=(2x+5)^{1/3}$: converges"),
                          (axs[1], lambda x: (x**3 - 5)/2, (1.4, 2.4), r"$g(x)=(x^3-5)/2$: diverges")]:
    x = np.linspace(*lim, 200)
    ax.plot(x, g(x), color=BLUE, label="$y=g(x)$")
    ax.plot(x, x, color=GRAY, lw=1, label="$y=x$")
    xk = 1.7 if "converges" in title else 2.08
    for k in range(6):
        y = g(xk)
        ax.plot([xk, xk], [xk, y], color=ORANGE, lw=1)
        ax.plot([xk, y], [y, y], color=ORANGE, lw=1)
        xk = y
    ax.set_xlim(*lim); ax.set_ylim(*lim); ax.set_title(title, fontsize=9); ax.set_xlabel("$x$")
axs[0].legend(loc="upper left", fontsize=8)
F.tight_layout()
save(F, "ch03_cobweb")

# 6. convergence comparison
def errs(method, n=14):
    out = []
    if method == "Bisection":
        a, b = 2.0, 3.0
        for _ in range(n):
            c = (a + b) / 2; out.append(abs(c - r))
            if f(a) * f(c) < 0: b = c
            else: a = c
    elif method == "Regula falsi":
        a, b = 2.0, 3.0
        for _ in range(n):
            c = (a * f(b) - b * f(a)) / (f(b) - f(a)); out.append(abs(c - r))
            if f(a) * f(c) < 0: b = c
            else: a = c
    elif method == "Secant":
        x0, x1 = 2.0, 3.0
        for _ in range(n):
            if f(x1) == f(x0): break
            x0, x1 = x1, x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0)); out.append(abs(x1 - r))
    else:
        xk = 3.0
        for _ in range(n):
            xk = xk - f(xk) / df(xk); out.append(abs(xk - r))
    return [max(e, 1e-16) for e in out]
F, ax = fig(5.4, 3.2)
for m, mk in [("Bisection", "o-"), ("Regula falsi", "s-"), ("Secant", "^-"), ("Newton", "D-")]:
    e = errs(m)
    ax.semilogy(range(1, len(e) + 1), e, mk, ms=3.5, label=m)
ax.set_ylim(1e-16, 2); ax.set_xlabel("iteration $k$"); ax.set_ylabel(r"error $|x_k-r|$"); ax.legend()
save(F, "ch03_convergence")

# 7. Newton cycle
g = lambda x: x**3 - 2*x + 2
dg = lambda x: 3*x**2 - 2
F, ax = fig(5.0, 3.0)
x = np.linspace(-2.2, 1.6, 300)
ax.plot(x, g(x), color=BLUE, label=r"$f(x)=x^3-2x+2$")
ax.axhline(0, color="black", lw=0.8)
for xk in [0.0, 1.0]:
    x1 = xk - g(xk) / dg(xk)
    t = np.linspace(min(xk, x1) - 0.1, max(xk, x1) + 0.1, 10)
    ax.plot(t, g(xk) + dg(xk) * (t - xk), "--", color=ORANGE, lw=1.2)
    ax.plot([xk, xk], [0, g(xk)], ":", color=GRAY)
    ax.plot(xk, g(xk), "o", color=ORANGE, ms=4)
ax.set_ylim(-3, 5); ax.set_xlabel("$x$"); ax.legend(loc="upper left")
save(F, "ch03_newton_cycle")
