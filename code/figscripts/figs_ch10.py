import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE

# direction field y' = x + y
F, ax = fig(4.8, 3.6)
X, Y = np.meshgrid(np.linspace(-2, 1, 16), np.linspace(-2, 2, 16))
S = X + Y; L = np.sqrt(1 + S**2)
ax.quiver(X, Y, 1/L, S/L, angles="xy", color=GRAY, width=0.003, headwidth=0, headlength=0, headaxislength=0, pivot="middle", scale=22)
xx = np.linspace(-2, 1, 200)
for C in [-1.5, -0.5, 0, 0.5, 1, 2]:
    ax.plot(xx, C*np.exp(xx) - xx - 1, color=BLUE, lw=1)
ax.plot(xx, 2*np.exp(xx) - xx - 1, color=RED, lw=2, label="$y(0)=1$")
ax.set_xlim(-2, 1); ax.set_ylim(-2, 2); ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.legend(loc="lower left")
save(F, "ch10_direction_field")

# Euler vs Heun vs RK4 with large h
f = lambda x, y: x + y; ex = lambda x: 2*np.exp(x) - x - 1
h = 0.25; xs = np.arange(0, 1.0001, h)
def run(m):
    y = [1.0]
    for x in xs[:-1]:
        yy = y[-1]
        if m == 0: yy += h*f(x, yy)
        elif m == 1: k1 = f(x, yy); k2 = f(x+h, yy+h*k1); yy += h/2*(k1+k2)
        else:
            k1 = f(x, yy); k2 = f(x+h/2, yy+h/2*k1); k3 = f(x+h/2, yy+h/2*k2); k4 = f(x+h, yy+h*k3); yy += h/6*(k1+2*k2+2*k3+k4)
        y.append(yy)
    return y
F, ax = fig(5.0, 3.0)
xx = np.linspace(0, 1, 200); ax.plot(xx, ex(xx), color="black", lw=1.2, label="exact")
for m, lab, mk in [(0, "Euler", "o--"), (1, "Heun", "s--"), (2, "RK4", "^--")]:
    ax.plot(xs, run(m), mk, ms=4, lw=1, label=lab)
ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.legend(); ax.set_title("$y'=x+y$, $y(0)=1$, $h=0.25$", fontsize=9)
save(F, "ch10_methods")

N = 1e6; beta, gamma = 0.3, 0.1
sol = solve_ivp(lambda t, u: [-beta*u[0]*u[1]/N, beta*u[0]*u[1]/N - gamma*u[1], gamma*u[1]], [0, 200], [N-10, 10, 0], t_eval=np.linspace(0, 200, 401), rtol=1e-8)
F, ax = fig(5.2, 2.9)
for k, lab, c in [(0, "susceptible $S$", BLUE), (1, "infected $I$", RED), (2, "recovered $R$", GREEN)]:
    ax.plot(sol.t, sol.y[k]/1e6, color=c, label=lab)
ax.set_xlabel("day"); ax.set_ylabel("people (millions)"); ax.legend(fontsize=8)
save(F, "ch10_sir")

a, b, c, d = 1.0, 0.1, 1.5, 0.075
sol = solve_ivp(lambda t, u: [a*u[0]-b*u[0]*u[1], -c*u[1]+d*u[0]*u[1]], [0, 15], [10, 5], max_step=0.01, rtol=1e-9)
F, axs = plt.subplots(1, 2, figsize=(6.4, 2.7))
axs[0].plot(sol.t, sol.y[0], label="prey"); axs[0].plot(sol.t, sol.y[1], label="predators")
axs[0].set_xlabel("time"); axs[0].legend(fontsize=8)
axs[1].plot(sol.y[0], sol.y[1], color=PURPLE); axs[1].plot(c/d, a/b, "o", color=RED)
axs[1].set_xlabel("prey"); axs[1].set_ylabel("predators"); axs[1].set_title("phase plane", fontsize=9)
F.tight_layout(); save(F, "ch10_lotka")
