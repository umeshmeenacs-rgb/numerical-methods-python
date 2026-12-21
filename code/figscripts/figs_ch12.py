import numpy as np
import matplotlib.pyplot as plt
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE

X, Y = np.meshgrid(np.linspace(-11, 11, 300), np.linspace(-2.2, 2.2, 300))
F, ax = fig(6.0, 2.9)
ax.contour(X, Y, X**2 + 10*Y**2, levels=[1, 5, 15, 30, 50, 80, 110], colors=GRAY, linewidths=0.6)
for lr, c in [(0.01, GREEN), (0.05, BLUE), (0.095, RED)]:
    v = np.array([10.0, 1.0]); P = [v]
    for k in range(40): v = v - lr*np.array([2*v[0], 20*v[1]]); P.append(v)
    P = np.array(P); ax.plot(P[:, 0], P[:, 1], "o-", ms=2.5, lw=1, color=c, label=f"learning rate {lr}")
ax.plot(0, 0, "*", color="black", ms=9); ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.legend(fontsize=8, loc="lower left")
ax.grid(False)
save(F, "ch12_gradient_descent")

F, ax = fig(4.6, 3.6)
x = np.linspace(0, 40, 400)
ax.plot(x, (100 - 2*x)/4, label="carpentry $2x+4y\\leq100$")
ax.plot(x, 35 - x, label="painting $x+y\\leq35$")
ax.plot(x, (150 - 3*x)/5, label="wood $3x+5y\\leq150$")
poly = np.array([[0, 0], [0, 25], [20, 15], [35, 0]])
ax.fill(poly[:, 0], poly[:, 1], color=BLUE, alpha=0.15)
for p in poly: ax.plot(*p, "o", color="black", ms=3.5)
ax.plot(20, 15, "o", color=RED, ms=7); ax.annotate("best: (20, 15)\nRs 18,500", (20, 15), xytext=(22, 21), fontsize=8.5, color=RED)
xx = np.linspace(5, 40, 10); ax.plot(xx, (18500 - 400*xx)/700, "--", color=RED, lw=1)
ax.set_xlim(0, 40); ax.set_ylim(0, 32); ax.set_xlabel("chairs $x$"); ax.set_ylabel("tables $y$"); ax.legend(fontsize=7.5, loc="upper right")
save(F, "ch12_lp")

f = lambda x: x**4 - 3*x**3 + 2; xx = np.linspace(-0.6, 3.1, 300)
F, ax = fig(4.8, 2.8)
ax.plot(xx, f(xx)); ax.plot(2.25, f(2.25), "o", color=RED); ax.plot(0, 2, "s", color=ORANGE)
ax.annotate("minimum $x=9/4$", (2.25, f(2.25)), xytext=(0.6, -6), fontsize=8.5, arrowprops=dict(arrowstyle="->"))
ax.annotate("$f'(0)=0$ but not a minimum", (0, 2), xytext=(0.3, 5), fontsize=8.5, arrowprops=dict(arrowstyle="->"))
ax.set_xlabel("$x$"); ax.set_ylabel("$f(x)=x^4-3x^3+2$")
save(F, "ch12_function")
