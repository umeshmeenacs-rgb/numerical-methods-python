import numpy as np
import matplotlib.pyplot as plt
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE, COLORS

# Gallery of plot types
F = plt.figure(figsize=(6.6, 7.2))
ax = F.add_subplot(3, 2, 1)
x = np.linspace(0, 2*np.pi, 200)
for k, c in zip([1, 2, 3], COLORS): ax.plot(x, np.sin(k*x)/k, color=c, label=f"$\\sin({k}x)/{k}$")
ax.set_title("(a) line plots: a family of curves", fontsize=9); ax.legend(fontsize=7)
ax = F.add_subplot(3, 2, 2)
rng = np.random.default_rng(1); xs = rng.uniform(0, 10, 40); ys = 2*xs + 1 + rng.normal(0, 2, 40)
p = np.polyfit(xs, ys, 1); ax.scatter(xs, ys, s=10, color=ORANGE); ax.plot([0, 10], np.polyval(p, [0, 10]), color=BLUE)
ax.set_title("(b) scatter plot with a fitted line", fontsize=9)
ax = F.add_subplot(3, 2, 3)
k = np.arange(1, 15); ax.semilogy(k, 0.5**k, "o-", ms=3, label="linear"); ax.semilogy(k[:5], [1e-1, 1e-2, 1e-4, 1e-8, 1e-16], "s-", ms=3, label="quadratic")
ax.set_title("(c) semilog plot: errors of iterations", fontsize=9); ax.legend(fontsize=7)
ax = F.add_subplot(3, 2, 4)
ax.hist(rng.normal(50, 10, 5000), bins=40, color=PURPLE, alpha=0.8); ax.set_title("(d) histogram of random numbers", fontsize=9)
ax = F.add_subplot(3, 2, 5)
X, Y = np.meshgrid(np.linspace(-2, 2, 200), np.linspace(-2, 2, 200)); Z = X**2 + 3*Y**2 + X*Y
cs = ax.contour(X, Y, Z, levels=8, cmap="viridis"); ax.clabel(cs, fontsize=6); ax.set_aspect("equal")
ax.set_title("(e) contour plot of $x^2+xy+3y^2$", fontsize=9)
ax = F.add_subplot(3, 2, 6, projection="3d")
X, Y = np.meshgrid(np.linspace(-2, 2, 60), np.linspace(-2, 2, 60)); Z = np.exp(-(X**2 + Y**2))
ax.plot_surface(X, Y, Z, cmap="viridis", linewidth=0); ax.set_title("(f) surface plot of $e^{-(x^2+y^2)}$", fontsize=9)
ax.tick_params(labelsize=6)
F.tight_layout(); save(F, "ch01_gallery")

# Anatomy of a plot
F, ax = fig(5.6, 3.4)
x = np.linspace(0, 4, 200)
ax.plot(x, np.exp(-x)*np.cos(3*x), label="damped wave")
ax.plot(x, np.exp(-x), "--", color=GRAY, label="envelope $e^{-x}$")
ax.set_title("Title: a damped oscillation"); ax.set_xlabel("x-axis label (with units)"); ax.set_ylabel("y-axis label")
ax.legend(loc="upper right")
ax.annotate("annotation with arrow", xy=(1.05, -0.33), xytext=(1.6, -0.6), arrowprops=dict(arrowstyle="->"), fontsize=8.5)
ax.annotate("grid lines help reading values", xy=(3, 0.2), fontsize=8.5, color=GRAY)
save(F, "ch01_anatomy")
