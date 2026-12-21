import numpy as np
import matplotlib.pyplot as plt
from style import fig, save, BLUE, ORANGE, GREEN, RED

n = 30
A = 2*np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
b = np.ones(n) / (n + 1)**2
xs = np.linalg.solve(A, b)
def run(method, omega=1.0, iters=400):
    x = np.zeros(n); errs = []
    for k in range(iters):
        if method == "J":
            x = (b - (A - np.diag(np.diag(A))) @ x) / np.diag(A)
        else:
            for i in range(n):
                gs = (b[i] - A[i, :i] @ x[:i] - A[i, i+1:] @ x[i+1:]) / A[i, i]
                x[i] = (1 - omega) * x[i] + omega * gs
        errs.append(max(np.max(np.abs(x - xs)), 1e-17))
    return errs
F, ax = fig(5.4, 3.0)
ax.semilogy(run("J"), label="Jacobi")
ax.semilogy(run("GS"), label="Gauss-Seidel")
ax.semilogy(run("GS", 2/(1+np.sin(np.pi/(n+1)))), label=r"SOR, $\omega=1.816$")
ax.set_xlabel("iteration $k$"); ax.set_ylabel("max error"); ax.set_ylim(1e-16, 1); ax.legend()
save(F, "ch05_iter_errors")

def sor_count(omega, tol=1e-8):
    x = np.zeros(n)
    for k in range(1, 20000):
        old = x.copy()
        for i in range(n):
            gs = (b[i] - A[i, :i] @ x[:i] - A[i, i+1:] @ x[i+1:]) / A[i, i]
            x[i] = (1 - omega) * x[i] + omega * gs
        if np.max(np.abs(x - old)) < tol: return k
om = np.linspace(1.0, 1.97, 40)
F, ax = fig(5.2, 2.8)
ax.plot(om, [sor_count(w) for w in om], "o-", ms=3)
ax.axvline(2/(1+np.sin(np.pi/(n+1))), color=RED, ls="--", lw=1)
ax.set_xlabel(r"relaxation factor $\omega$"); ax.set_ylabel("iterations")
save(F, "ch05_sor_omega")

# plate
m = 39
T = np.zeros((m+2, m+2)); T[0, :] = 100
for k in range(3000):
    T[1:-1, 1:-1] = 0.25*(T[:-2, 1:-1] + T[2:, 1:-1] + T[1:-1, :-2] + T[1:-1, 2:])
F, ax = fig(4.2, 3.4)
im = ax.imshow(T, cmap="inferno", extent=[0, 1, 0, 1])
cs = ax.contour(np.linspace(0, 1, m+2), np.linspace(1, 0, m+2), T, levels=[5, 10, 25, 50, 75], colors="white", linewidths=0.7)
ax.clabel(cs, fontsize=7, fmt="%d")
ax.grid(False); F.colorbar(im, ax=ax, label=r"temperature ($^\circ$C)")
ax.set_xlabel("$x$"); ax.set_ylabel("$y$")
save(F, "ch05_plate")

# nonlinear system
F, ax = fig(4.2, 3.6)
t = np.linspace(0, 2*np.pi, 300)
ax.plot(2*np.cos(t), 2*np.sin(t), label="$x^2+y^2=4$")
x = np.linspace(0.2, 3, 200)
ax.plot(x, 1/x, color=ORANGE, label="$xy=1$"); ax.plot(-x, -1/x, color=ORANGE)
r1, r2 = 1.93185165257814, 0.51763809020504
ax.plot([r1, r2, -r1, -r2], [r2, r1, -r2, -r1], "o", color=RED, label="solutions")
ax.set_aspect("equal"); ax.set_xlim(-3, 3); ax.set_ylim(-3, 3); ax.legend(fontsize=8, loc="lower right")
save(F, "ch05_nonlinear")
