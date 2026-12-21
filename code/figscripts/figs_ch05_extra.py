import numpy as np
import matplotlib.pyplot as plt
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE

# 1-2. paths
def paths(step, n=6, start=(0.0, 0.0)):
    P = [start]
    for _ in range(n): P.append(step(*P[-1]))
    return np.array(P)
F, axs = plt.subplots(1, 2, figsize=(6.6, 3.0))
x = np.linspace(-0.5, 2, 50)
for ax in axs:
    ax.plot(x, 4*x - 2, color=GRAY, lw=1, label="$4x-y=2$"); ax.plot(x, (7 - x)/3, color=GRAY, lw=1, ls="--", label="$x+3y=7$")
    ax.plot(1, 2, "*", color=RED, ms=10)
J = paths(lambda x, y: ((2 + y)/4, (7 - x)/3)); G = paths(lambda x, y: ((2 + y)/4, (7 - (2 + y)/4)/3))
axs[0].plot(J[:, 0], J[:, 1], "o-", color=BLUE, ms=3.5, label="Jacobi")
GS = [(0, 0)]
for k in range(5):
    xg, yg = GS[-1]; xn = (2 + yg)/4; GS.append((xn, yg)); GS.append((xn, (7 - xn)/3))
GS = np.array(GS); axs[0].plot(GS[:, 0], GS[:, 1], "s-", color=ORANGE, ms=3, label="Gauss-Seidel")
axs[0].set_xlim(-0.2, 1.6); axs[0].set_ylim(-0.2, 2.6); axs[0].legend(fontsize=7, loc="lower right"); axs[0].set_title("diagonally dominant order: converges", fontsize=8.5)
D = [(0.9, 1.9)]
for k in range(4):
    xg, yg = D[-1]; xn = 7 - 3*yg; D.append((xn, yg)); D.append((xn, 4*xn - 2))
D = np.array(D); axs[1].plot(D[:, 0], D[:, 1], "s-", color=RED, ms=3, label="Gauss-Seidel, swapped order")
axs[1].set_xlim(-0.5, 2); axs[1].set_ylim(-1, 5); axs[1].legend(fontsize=7, loc="upper left"); axs[1].set_title("equations swapped: diverges", fontsize=8.5)
for ax in axs: ax.set_xlabel("$x$")
axs[0].set_ylabel("$y$")
F.tight_layout(); save(F, "ch05_paths")

# 3. plate progress
m = 29; T = np.zeros((m+2, m+2)); T[0, :] = 100
snaps = {}
for k in range(1, 1501):
    for i in range(1, m+1):
        T[i, 1:-1] = 0.25*(T[i-1, 1:-1] + T[i+1, 1:-1] + np.r_[T[i, 0:-2]] + T[i, 2:])
    if k in (1, 10, 100, 1500): snaps[k] = T.copy()
F, axs = plt.subplots(1, 4, figsize=(6.8, 1.9))
for ax, (k, S) in zip(axs, snaps.items()):
    ax.imshow(S, cmap="inferno", vmin=0, vmax=100); ax.set_title(f"after {k} sweep{'s' if k > 1 else ''}", fontsize=8); ax.set_xticks([]); ax.set_yticks([])
F.tight_layout(); save(F, "ch05_plate_progress")

# 4. rho of SOR vs omega
n = 30; A = 2*np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
Dm = np.diag(np.diag(A)); L = np.tril(A, -1); U = np.triu(A, 1)
om = np.linspace(0.05, 1.98, 120)
rho = [max(abs(np.linalg.eigvals(np.linalg.solve(Dm + w*L, (1 - w)*Dm - w*U)))) for w in om]
F, ax = fig(5.0, 2.8)
ax.plot(om, rho); ax.axvline(2/(1 + np.sin(np.pi/(n+1))), color=RED, ls="--", lw=1)
ax.axhline(1, color=GRAY, lw=0.8); ax.set_xlabel(r"$\omega$"); ax.set_ylabel(r"$\rho(T_\omega)$")
ax.text(1.05, 0.55, "Gauss-Seidel at $\\omega=1$", fontsize=8); ax.plot(1, rho[np.argmin(abs(om - 1))], "o", color=ORANGE)
save(F, "ch05_sor_rho")

# 5. steepest descent vs CG
Aq = np.array([[3., 1.], [1., 8.]]); bq = np.array([1., 2.]); xs = np.linalg.solve(Aq, bq)
X, Y = np.meshgrid(np.linspace(-1.6, 1.6, 200), np.linspace(-0.8, 1.0, 200))
Z = 0.5*(Aq[0, 0]*X**2 + 2*Aq[0, 1]*X*Y + Aq[1, 1]*Y**2) - bq[0]*X - bq[1]*Y
F, ax = fig(5.4, 3.0); ax.contour(X, Y, Z, levels=14, colors=GRAY, linewidths=0.5)
x = np.array([-1.5, -0.6]); P = [x.copy()]
for k in range(12):
    r = bq - Aq@x; a = (r@r)/(r@Aq@r); x = x + a*r; P.append(x.copy())
P = np.array(P); ax.plot(P[:, 0], P[:, 1], "o-", ms=3, color=ORANGE, label="steepest descent")
x = np.array([-1.5, -0.6]); r = bq - Aq@x; p = r.copy(); C = [x.copy()]
for k in range(2):
    a = (r@r)/(p@Aq@p); x = x + a*p; rn = r - a*Aq@p; p = rn + (rn@rn)/(r@r)*p; r = rn; C.append(x.copy())
C = np.array(C); ax.plot(C[:, 0], C[:, 1], "s-", ms=4, color=BLUE, lw=2, label="conjugate gradient (2 steps)")
ax.plot(*xs, "*", color=RED, ms=10); ax.legend(fontsize=8, loc="upper right"); ax.grid(False); ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$")
save(F, "ch05_cg")
