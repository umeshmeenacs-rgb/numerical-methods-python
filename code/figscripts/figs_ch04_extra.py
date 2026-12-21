import math, time
import numpy as np
import matplotlib.pyplot as plt
from scipy import sparse
from scipy.linalg import lu
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE

# 1. elimination stages
A = np.array([[2., 1, -1, 3, 1], [4, 1, 0, 7, 3], [-2, 2, 4, -1, 2], [6, 2, 1, 9, 4], [2, 3, 2, 1, 5]])
F, axs = plt.subplots(1, 4, figsize=(6.8, 1.9))
M = A.copy()
for k, ax in enumerate(axs):
    ax.imshow(np.abs(M) > 1e-12, cmap="Blues", vmin=0, vmax=4)
    for i in range(5):
        for j in range(5):
            ax.text(j, i, f"{M[i, j]:.3g}" if abs(M[i, j]) > 1e-12 else "0", ha="center", va="center", fontsize=6)
    ax.set_xticks([]); ax.set_yticks([]); ax.set_title(["original", "after column 1", "after column 2", "after column 3"][k], fontsize=8)
    if k < 3:
        for i in range(k+1, 5): M[i] -= M[i, k]/M[k, k]*M[k]
F.tight_layout(); save(F, "ch04_elim_stages")

# 2. three planes
from mpl_toolkits.mplot3d import Axes3D  # noqa
F = plt.figure(figsize=(4.6, 4.0)); ax = F.add_subplot(111, projection="3d")
X, Y = np.meshgrid(np.linspace(-1, 3, 12), np.linspace(0, 4, 12))
for (a, b, c, d), col in zip([(1, 1, 1, 6), (2, 3, 4, 20), (3, 2, 5, 22)], [BLUE, ORANGE, GREEN]):
    ax.plot_surface(X, Y, (d - a*X - b*Y)/c, alpha=0.35, color=col, linewidth=0)
ax.scatter([1], [2], [3], color=RED, s=40); ax.text(1.2, 2.2, 3.6, "(1, 2, 3)", color=RED, fontsize=9)
ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$"); ax.set_zlabel("$x_3$"); ax.set_zlim(-2, 8); ax.tick_params(labelsize=7); ax.set_xticks([-1, 0, 1, 2, 3]); ax.set_yticks([0, 1, 2, 3, 4])
ax.view_init(20, -60)
save(F, "ch04_planes")

# 3. sparsity and fill-in
n = 12
T = sparse.diags([np.ones(n-1), -2*np.ones(n), np.ones(n-1)], [-1, 0, 1]).toarray()
m = 5; I = np.eye(m); Tm = sparse.diags([np.ones(m-1), -4*np.ones(m), np.ones(m-1)], [-1, 0, 1]).toarray(); S = np.eye(m, k=1) + np.eye(m, k=-1)
L2 = np.kron(I, Tm) + np.kron(S, I)
arrow = 4*np.eye(n); arrow[0, :] = 1; arrow[:, 0] = 1; arrow[0, 0] = n
P, Lf, Uf = lu(arrow); fill1 = (np.abs(Lf) + np.abs(Uf)) > 1e-12
rev = arrow[::-1, ::-1]; P, Lr, Ur = lu(rev); fill2 = (np.abs(Lr) + np.abs(Ur)) > 1e-12
F, axs = plt.subplots(1, 4, figsize=(6.8, 2.0))
for ax, Mx, t in zip(axs, [T, L2, fill1, fill2], ["tridiagonal", "2-D Laplace (5-point)", "arrow: L+U fill-in", "arrow reversed: no fill"]):
    ax.spy(Mx, markersize=2.5 if Mx.shape[0] > 20 else 4, color=BLUE); ax.set_title(t, fontsize=7.5); ax.set_xticks([]); ax.set_yticks([])
F.tight_layout(); save(F, "ch04_sparsity")

# 4. cost comparison
n = np.arange(2, 26)
F, ax = fig(5.0, 2.9)
ax.semilogy(n, [math.factorial(k+1) for k in n], "o-", ms=3, label="Cramer's rule, $\\approx(n+1)!$")
ax.semilogy(n, 2*n**3/3, "s-", ms=3, label="Gauss elimination, $\\approx 2n^3/3$")
ax.axhline(1e9, color=GRAY, ls=":", lw=1); ax.text(2.3, 2e9, "about 1 second on a laptop", fontsize=8, color=GRAY)
ax.set_xlabel("number of unknowns $n$"); ax.set_ylabel("operations"); ax.legend(fontsize=8)
save(F, "ch04_cost")
