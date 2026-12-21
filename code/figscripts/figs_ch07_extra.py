import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import BarycentricInterpolator, CubicHermiteSpline, CubicSpline
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE, COLORS

yr = np.array([1891., 1901, 1911, 1921, 1931]); pop = np.array([46., 66, 81, 93, 101])
xx = np.linspace(1886, 1936, 300)
F, ax = fig(5.4, 3.1)
for k, c in zip(range(1, 5), COLORS):
    ax.plot(xx, BarycentricInterpolator(yr[:k+1], pop[:k+1])(xx), color=c, lw=1.2, label=f"degree {k} (first {k+1} points)")
ax.plot(yr, pop, "ko", ms=4); ax.axvline(1895, color=GRAY, ls=":", lw=1); ax.text(1895.5, 40, "1895", fontsize=8, color=GRAY)
ax.set_ylim(30, 115); ax.set_xlabel("year"); ax.set_ylabel("population (thousands)"); ax.legend(fontsize=7.5)
save(F, "ch07_buildup")

n = 10; xx = np.linspace(-1, 1, 1000)
xe = np.linspace(-1, 1, n+1); xc = np.cos((2*np.arange(n+1)+1)*np.pi/(2*n+2))
we = np.prod([xx - t for t in xe], axis=0); wc = np.prod([xx - t for t in xc], axis=0)
F, ax = fig(5.4, 2.9)
ax.plot(xx, np.abs(we), label="equally spaced nodes"); ax.plot(xx, np.abs(wc), label="Chebyshev nodes")
ax.plot(xe, 0*xe, "|", color=BLUE, ms=10); ax.plot(xc, 0*xc - 0.0003, "|", color=ORANGE, ms=10)
ax.set_xlabel("$x$"); ax.set_ylabel(r"$|\omega(x)|=\prod|x-x_i|$"); ax.legend(fontsize=8)
save(F, "ch07_nodepoly")

x = np.array([0, np.pi/2]); H = CubicHermiteSpline(x, np.sin(x), np.cos(x)); xx = np.linspace(-0.2, np.pi/2+0.2, 200)
F, ax = fig(5.0, 2.9)
ax.plot(xx, np.sin(xx), color="black", lw=1.2, label=r"$\sin x$"); ax.plot(xx, H(xx), "--", color=BLUE, label="Hermite cubic")
ax.plot(xx, BarycentricInterpolator(x, np.sin(x))(xx), ":", color=ORANGE, label="straight line (values only)")
for xi in x:
    t = np.linspace(xi - 0.35, xi + 0.35, 5); ax.plot(t, np.sin(xi) + np.cos(xi)*(t - xi), color=RED, lw=2)
ax.plot(x, np.sin(x), "o", color=RED); ax.legend(fontsize=8); ax.set_xlabel("$x$")
save(F, "ch07_hermite")

f = lambda x: np.sin(3*x)*np.exp(-x/2); x = np.linspace(0, 4, 9); xx = np.linspace(0, 4, 400)
F, axs = plt.subplots(1, 2, figsize=(6.6, 2.7))
axs[0].plot(xx, f(xx), color="black", lw=1, label="$f$"); axs[0].plot(xx, np.interp(xx, x, f(x)), color=ORANGE, label="piecewise linear")
axs[0].plot(xx, CubicSpline(x, f(x))(xx), "--", color=BLUE, label="cubic spline"); axs[0].plot(x, f(x), "ko", ms=3); axs[0].legend(fontsize=7)
axs[1].semilogy(xx, np.abs(np.interp(xx, x, f(x)) - f(xx)) + 1e-12, color=ORANGE, label="linear")
axs[1].semilogy(xx, np.abs(CubicSpline(x, f(x))(xx) - f(xx)) + 1e-12, color=BLUE, label="spline"); axs[1].set_ylim(1e-5, 1)
axs[1].set_title("error", fontsize=9); axs[1].legend(fontsize=7)
F.tight_layout(); save(F, "ch07_linear_vs_spline")

xx = np.linspace(1880, 1961, 300); P = BarycentricInterpolator(yr, pop)
F, ax = fig(5.2, 2.8)
ax.plot(xx, P(xx), color=BLUE, label="degree-4 interpolant"); ax.plot(yr, pop, "ko", ms=4)
ax.axvspan(1891, 1931, color=GREEN, alpha=0.1); ax.axvspan(1931, 1961, color=RED, alpha=0.08)
ax.text(1900, 20, "interpolation\n(reliable)", fontsize=8, color=GREEN); ax.text(1937, 20, "extrapolation\n(unreliable)", fontsize=8, color=RED)
ax.set_xlabel("year"); ax.set_ylabel("population (thousands)"); ax.set_ylim(0, 130)
save(F, "ch07_extrapolation")
