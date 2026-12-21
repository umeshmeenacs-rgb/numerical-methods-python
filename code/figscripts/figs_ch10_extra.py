import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE, COLORS

# 1 Euler geometry for y' = y
h = 0.4; xs = np.arange(0, 1.61, h); ys = [1.0]
for x in xs[:-1]: ys.append(ys[-1]*(1 + h))
xx = np.linspace(0, 1.7, 200)
F, ax = fig(5.2, 3.2)
ax.plot(xx, np.exp(xx), color="black", lw=1.5, label="true solution $e^x$")
for i, x in enumerate(xs[:-1]):
    ax.plot(xx[(xx >= x) & (xx <= x + h)], ys[i]*np.exp(xx[(xx >= x) & (xx <= x + h)] - x), ":", color=GRAY, lw=1)
ax.plot(xs, ys, "o-", color=ORANGE, label="Euler steps (tangent lines)")
ax.annotate("", xy=(1.6, ys[-1]), xytext=(1.6, np.exp(1.6)), arrowprops=dict(arrowstyle="<->", color=RED))
ax.text(1.62, (ys[-1] + np.exp(1.6))/2, "global\nerror", color=RED, fontsize=8)
ax.text(0.05, 3.6, "dotted: true curves through each\ncomputed point (local error\n= gap after one step)", fontsize=7.5, color=GRAY)
ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.legend(fontsize=8, loc="upper left", bbox_to_anchor=(0, 0.8))
save(F, "ch10_euler_geometry")

# 2 RK4 slopes
f = lambda x, y: x + y; x0, y0, hh = 0.0, 1.0, 0.5
k1 = f(x0, y0); k2 = f(x0 + hh/2, y0 + hh/2*k1); k3 = f(x0 + hh/2, y0 + hh/2*k2); k4 = f(x0 + hh, y0 + hh*k3)
y1 = y0 + hh/6*(k1 + 2*k2 + 2*k3 + k4); xx = np.linspace(-0.05, 0.6, 100)
F, ax = fig(5.2, 3.2)
ax.plot(xx, 2*np.exp(xx) - xx - 1, color="black", lw=1.4, label="exact solution")
pts = [(x0, y0, k1, "$k_1$"), (x0 + hh/2, y0 + hh/2*k1, k2, "$k_2$"), (x0 + hh/2, y0 + hh/2*k2, k3, "$k_3$"), (x0 + hh, y0 + hh*k3, k4, "$k_4$")]
for (px, py, k, lab), c in zip(pts, COLORS):
    t = np.linspace(px - 0.07, px + 0.07, 5); ax.plot(t, py + k*(t - px), color=c, lw=2.5); ax.plot(px, py, "o", color=c, ms=4)
    ax.text(px + 0.02, py - 0.12, f"{lab}={k:.3f}", color=c, fontsize=8)
ax.plot(x0 + hh, y1, "*", color=RED, ms=11, label=f"RK4 result $y_1={y1:.4f}$")
ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.legend(fontsize=8, loc="upper left"); ax.set_title("$y'=x+y$, one step with $h=0.5$", fontsize=9)
save(F, "ch10_rk4_slopes")

# 3 stability regions
X, Y = np.meshgrid(np.linspace(-3.5, 1.5, 500), np.linspace(-3.2, 3.2, 500)); Z = X + 1j*Y
F, ax = fig(5.0, 3.6)
for (name, R), c in zip([("RK4", 1 + Z + Z**2/2 + Z**3/6 + Z**4/24), ("Heun", 1 + Z + Z**2/2), ("Euler", 1 + Z)], [GREEN, ORANGE, BLUE]):
    ax.contourf(X, Y, (np.abs(R) <= 1).astype(float), levels=[0.5, 1.5], colors=[c], alpha=0.25)
    ax.contour(X, Y, np.abs(R), levels=[1], colors=[c], linewidths=1.5)
    ax.plot([], [], color=c, label=name)
ax.axhline(0, color="black", lw=0.6); ax.axvline(0, color="black", lw=0.6)
ax.set_xlabel(r"Re$(h\lambda)$"); ax.set_ylabel(r"Im$(h\lambda)$"); ax.set_aspect("equal"); ax.legend(fontsize=8, loc="upper right")
save(F, "ch10_stability")

# 4 adaptive steps
fq = lambda t, y: -y + 40*np.exp(-((t - 5)/0.3)**2)
sol = solve_ivp(fq, [0, 10], [0.0], method="RK45", rtol=1e-8, atol=1e-10)
F, axs = plt.subplots(2, 1, figsize=(5.4, 3.6), sharex=True)
axs[0].plot(sol.t, sol.y[0], "o-", ms=2, lw=1); axs[0].set_ylabel("$y$")
axs[1].semilogy(0.5*(sol.t[1:] + sol.t[:-1]), np.diff(sol.t), "o-", ms=2, lw=1, color=ORANGE); axs[1].set_ylabel("step size"); axs[1].set_xlabel("$t$")
F.tight_layout(); save(F, "ch10_adaptive")

# 5 pendulum phase portrait
T, W = np.meshgrid(np.linspace(-np.pi*1.5, np.pi*1.5, 25), np.linspace(-7, 7, 21))
dT, dW = W, -9.81*np.sin(T); L = np.hypot(dT, dW) + 1e-9
F, ax = fig(5.6, 3.3)
ax.quiver(T, W, dT/L, dW/L, color=GRAY, scale=40, width=0.002)
for th0, w0, c in [(0.5, 0, BLUE), (1.5, 0, GREEN), (2.8, 0, ORANGE), (-4.7, 6.6, RED)]:
    s = solve_ivp(lambda t, u: [u[1], -9.81*np.sin(u[0])], [0, 6], [th0, w0], max_step=0.01)
    ax.plot(s.y[0], s.y[1], color=c, lw=1.3)
ax.set_xlim(-np.pi*1.5, np.pi*1.5); ax.set_xlabel(r"angle $\theta$"); ax.set_ylabel(r"angular velocity $\omega$")
ax.text(-4.6, 7.4, "red: enough energy to go over the top", color=RED, fontsize=8)
save(F, "ch10_phase")
