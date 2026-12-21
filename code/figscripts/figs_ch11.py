import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE

F, ax = fig(5.0, 3.0)
for s, c in [(-10, ORANGE), (-6, GREEN), (-8, BLUE)]:
    sol = solve_ivp(lambda x, u: [u[1], 1.5*u[0]**2], [0, 1], [4, s], max_step=0.01, rtol=1e-9)
    ax.plot(sol.t, sol.y[0], color=c, lw=2 if s == -8 else 1.2, label=f"$y'(0)={s}$")
ax.plot([0, 1], [4, 1], "o", color=RED, zorder=3); ax.text(0.9, 1.4, "target\n$y(1)=1$", color=RED, fontsize=8)
ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.legend(fontsize=8)
save(F, "ch11_shooting")

def ftcs(r, nx, t_end, snaps):
    h = 1/nx; k = r*h*h; x = np.linspace(0, 1, nx+1); u = np.sin(np.pi*x); out = {}; t = 0; n = int(round(t_end/k))
    for i in range(1, n+1):
        u[1:-1] = u[1:-1] + r*(u[2:] - 2*u[1:-1] + u[:-2]); t = i*k
        for s in snaps:
            if abs(t - s) < k/2: out[s] = u.copy()
    return x, out
F, axs = plt.subplots(1, 2, figsize=(6.4, 2.8))
x, out = ftcs(0.4, 20, 0.3, [0.0125, 0.05, 0.1, 0.2, 0.3])
axs[0].plot(x, np.sin(np.pi*x), color="black", lw=1, label="$t=0$")
for s, u in out.items(): axs[0].plot(x, u, "o-", ms=2.5, lw=1, label=f"$t={s}$")
axs[0].set_title("$r=0.4$: stable", fontsize=9); axs[0].legend(fontsize=7); axs[0].set_xlabel("$x$")
x, out = ftcs(0.6, 20, 0.21, [0.18, 0.21])
for s, u in out.items(): axs[1].plot(x, u, "o-", ms=2.5, lw=1, label=f"$t={s}$")
axs[1].set_title("$r=0.6$: unstable oscillations grow", fontsize=9); axs[1].legend(fontsize=7); axs[1].set_xlabel("$x$")
F.tight_layout(); save(F, "ch11_heat")

nx = 100; h = 1/nx; c = 1; C = 1.0; k = C*h; x = np.linspace(0, 1, nx+1)
u0 = np.where(x < 0.3, x/0.3, (1-x)/0.7)*0.05; u1 = u0.copy(); u1[1:-1] = u0[1:-1] + C**2/2*(u0[2:]-2*u0[1:-1]+u0[:-2])
F, ax = fig(5.4, 2.9)
snaps = {0: u0.copy()}; n = 1
while n < 100:
    u2 = np.zeros_like(u1); u2[1:-1] = 2*u1[1:-1] - u0[1:-1] + C**2*(u1[2:]-2*u1[1:-1]+u1[:-2]); u0, u1 = u1, u2; n += 1
    if n in (20, 50, 70, 100): snaps[n] = u1.copy()
for n, u in snaps.items(): ax.plot(x, u, label=f"$t={n*k:.2f}$")
ax.set_xlabel("$x$"); ax.set_ylabel("$u$"); ax.legend(fontsize=7, ncol=2)
save(F, "ch11_wave")
