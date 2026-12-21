import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from scipy.linalg import eigh
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE, COLORS

# 1. power method directions
A = np.array([[2., 1.], [1., 2.]]); x = np.array([1., -0.6])
F, ax = fig(4.4, 3.4)
t = np.linspace(0, 2*np.pi, 200); ax.plot(np.cos(t), np.sin(t), color=GRAY, lw=0.8)
cm = plt.cm.viridis
for k in range(7):
    v = x/np.linalg.norm(x)
    ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=cm(k/7), lw=1.6))
    ax.text(1.08*v[0], 1.08*v[1], f"$x_{k}$", fontsize=8, color=cm(k/7))
    x = A @ x
ax.plot([-1.3, 1.3], [-1.3, 1.3], "--", color=RED, lw=1); ax.text(0.95, 1.15, "dominant\neigenvector", color=RED, fontsize=8)
ax.set_aspect("equal"); ax.set_xlim(-1.3, 1.5); ax.set_ylim(-1.0, 1.4)
save(F, "ch06_power_directions")

# 2. Gerschgorin
A = np.array([[10., 1., 0.5], [0.2, 8., 0.3], [1., -1., 2.]])
F, ax = fig(5.4, 2.6)
for i, c in enumerate([BLUE, ORANGE, GREEN]):
    r = np.sum(np.abs(A[i])) - abs(A[i, i])
    ax.add_patch(Circle((A[i, i], 0), r, fc=c, alpha=0.2, ec=c, lw=1.5)); ax.plot(A[i, i], 0, "+", color=c)
ev = np.linalg.eigvals(A); ax.plot(ev.real, ev.imag, "k*", ms=9, label="eigenvalues")
ax.set_aspect("equal"); ax.set_xlim(-0.8, 12.5); ax.set_ylim(-2.4, 2.4); ax.set_xlabel("real part"); ax.set_ylabel("imaginary part"); ax.legend(fontsize=8)
save(F, "ch06_gerschgorin")

# 3. QR iterations heatmaps
rng = np.random.default_rng(3); B = rng.normal(size=(6, 6)); S = B + B.T + np.diag([12, 8, 5, 2, -1, -4])
F, axs = plt.subplots(1, 4, figsize=(6.8, 1.9)); Ak = S.copy(); it = 0
for ax, k in zip(axs, [0, 3, 10, 40]):
    while it < k:
        Q, R = np.linalg.qr(Ak); Ak = R @ Q; it += 1
    ax.imshow(np.log10(np.abs(Ak) + 1e-16), cmap="magma", vmin=-8, vmax=1.3); ax.set_title(f"$A_{{{k}}}$", fontsize=9); ax.set_xticks([]); ax.set_yticks([])
F.tight_layout(); save(F, "ch06_qr_heat")

# 4. building modes
m, kk = 1000.0, 2.0e6; K = kk*np.array([[2., -1, 0], [-1, 2, -1], [0, -1, 1]]); w2, V = eigh(K, m*np.eye(3))
F, axs = plt.subplots(1, 3, figsize=(6.0, 2.8), sharey=True)
for i, ax in enumerate(axs):
    v = V[:, i]/V[np.argmax(abs(V[:, i])), i]; xs = np.r_[0, v]*0.8; ys = np.arange(4)
    ax.plot(np.zeros(4), ys, ":", color=GRAY); ax.plot(xs, ys, "o-", color=COLORS[i], lw=2, ms=6)
    for y, xv in zip(ys[1:], xs[1:]): ax.plot([xv - 0.25, xv + 0.25], [y, y], color="black", lw=3)
    ax.set_xlim(-1.3, 1.3); ax.set_title(f"mode {i+1}: {np.sqrt(w2[i])/(2*np.pi):.2f} Hz", fontsize=9); ax.set_xticks([])
axs[0].set_yticks([0, 1, 2, 3]); axs[0].set_yticklabels(["ground", "floor 1", "floor 2", "floor 3"])
F.tight_layout(); save(F, "ch06_modes")

# 5. SVD images
x = np.linspace(-1, 1, 120); X, Y = np.meshgrid(x, x); R = np.sqrt(X**2 + Y**2)
img = np.exp(-((R - 0.6)/0.08)**2) + 1.0*(np.abs(X + Y) < 0.12) + 0.6*((X - 0.2)**2 + (Y + 0.3)**2 < 0.05)
U, s, Vt = np.linalg.svd(img)
F, axs = plt.subplots(1, 4, figsize=(6.8, 1.95))
for ax, k in zip(axs[:3], [None, 5, 20]):
    im = img if k is None else (U[:, :k]*s[:k])@Vt[:k]
    ax.imshow(im, cmap="gray_r"); ax.set_xticks([]); ax.set_yticks([]); ax.set_title("original" if k is None else f"rank {k}", fontsize=9)
axs[3].semilogy(s[:60], "o", ms=2); axs[3].set_title("singular values", fontsize=9); axs[3].tick_params(labelsize=7)
F.tight_layout(); save(F, "ch06_svd")

# 6. markov convergence
P = np.array([[0.80, 0.10, 0.15], [0.15, 0.85, 0.10], [0.05, 0.05, 0.75]]); x = np.array([1/3, 1/3, 1/3]); H = [x]
for k in range(36): x = P@x; H.append(x)
H = np.array(H); F, ax = fig(5.0, 2.7)
for j, lab in enumerate(["network P", "network Q", "network R"]): ax.plot(H[:, j], label=lab)
ax.set_xlabel("month"); ax.set_ylabel("market share"); ax.legend(fontsize=8)
save(F, "ch06_markov")
