import numpy as np
import matplotlib.pyplot as plt
from scipy import sparse
from scipy.sparse.linalg import spsolve
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE, COLORS

# 1 heat surface u(x,t)
nx = 40; r = 0.4; h = 1/nx; k = r*h*h; x = np.linspace(0, 1, nx+1); u = np.where(x < 0.5, 2*x, 2 - 2*x)
U = [u.copy()]; T = [0]
for n in range(1, 1001):
    u[1:-1] = u[1:-1] + r*(u[2:] - 2*u[1:-1] + u[:-2])
    if n % 20 == 0: U.append(u.copy()); T.append(n*k)
X, TT = np.meshgrid(x, T)
F = plt.figure(figsize=(5.4, 3.8)); ax = F.add_subplot(111, projection="3d")
ax.plot_surface(X, TT, np.array(U), cmap="inferno", linewidth=0)
ax.set_xlabel("$x$"); ax.set_ylabel("$t$"); ax.set_zlabel("$u$"); ax.view_init(28, -125); ax.tick_params(labelsize=7)
save(F, "ch11_heat_surface")

# 2 wave space-time
nx = 100; C = 1.0; h = 1/nx; k = C*h; x = np.linspace(0, 1, nx+1)
u0 = np.where(x < 0.3, x/0.3, (1 - x)/0.7)*0.05; u1 = u0.copy(); u1[1:-1] = u0[1:-1] + 0.5*(u0[2:] - 2*u0[1:-1] + u0[:-2])
rows = [u0, u1]
for n in range(398):
    u2 = np.zeros_like(u1); u2[1:-1] = 2*u1[1:-1] - u0[1:-1] + (u1[2:] - 2*u1[1:-1] + u1[:-2]); u0, u1 = u1, u2; rows.append(u2)
F, ax = fig(5.0, 3.2)
im = ax.imshow(np.array(rows), aspect="auto", origin="lower", extent=[0, 1, 0, len(rows)*k], cmap="RdBu_r", vmin=-0.05, vmax=0.05)
F.colorbar(im, ax=ax, label="displacement"); ax.set_xlabel("$x$"); ax.set_ylabel("$t$"); ax.grid(False)
save(F, "ch11_wave_spacetime")

# 3 Poisson membrane
m = 49; hh = 1/(m+1)
Tm = sparse.diags([np.ones(m-1), -4*np.ones(m), np.ones(m-1)], [-1, 0, 1]); S = sparse.diags([np.ones(m-1), np.ones(m-1)], [-1, 1])
L = (sparse.kron(sparse.identity(m), Tm) + sparse.kron(S, sparse.identity(m))).tocsr()
uu = np.zeros((m+2, m+2)); uu[1:-1, 1:-1] = spsolve(L, np.full(m*m, -2*hh*hh)).reshape(m, m)
g = np.linspace(0, 1, m+2); GX, GY = np.meshgrid(g, g)
F = plt.figure(figsize=(4.8, 3.6)); ax = F.add_subplot(111, projection="3d")
ax.plot_surface(GX, GY, uu, cmap="viridis", linewidth=0); ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.tick_params(labelsize=7)
save(F, "ch11_poisson")

# 4 2-D heat snapshots
m = 41; r = 0.2; u = np.zeros((m, m)); u[18:23, 18:23] = 100
F, axs = plt.subplots(1, 4, figsize=(6.8, 1.9)); snaps = {0: u.copy()}
for n in range(1, 801):
    u[1:-1, 1:-1] += r*(u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] - 4*u[1:-1, 1:-1])
    if n in (20, 200, 800): snaps[n] = u.copy()
for ax, (n, s) in zip(axs, snaps.items()):
    ax.imshow(s, cmap="inferno", vmin=0, vmax=max(s.max(), 1)); ax.set_title(f"step {n}", fontsize=8); ax.set_xticks([]); ax.set_yticks([])
F.tight_layout(); save(F, "ch11_heat2d")

# 5 Neumann vs Dirichlet profiles
nx = 20; r = 0.4; h = 1/nx; k = r*h*h; x = np.linspace(0, 1, nx+1)
F, ax = fig(5.0, 2.9)
for kind, ls in [("both ends at 0", "--"), ("right end insulated", "-")]:
    u = np.ones(nx+1); u[0] = 0
    if kind == "both ends at 0": u[-1] = 0
    for n in range(1, 401):
        new = u.copy(); new[1:-1] = u[1:-1] + r*(u[2:] - 2*u[1:-1] + u[:-2])
        if kind != "both ends at 0": new[-1] = u[-1] + r*(2*u[-2] - 2*u[-1])
        u = new
        if n in (50, 400): ax.plot(x, u, ls, color=BLUE if n == 50 else ORANGE, label=f"{kind}, t={n*k:.2f}")
ax.set_xlabel("$x$"); ax.set_ylabel("$u$"); ax.legend(fontsize=7)
save(F, "ch11_neumann")
