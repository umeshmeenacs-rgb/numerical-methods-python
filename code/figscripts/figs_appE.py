import numpy as np
import matplotlib.pyplot as plt
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE, COLORS

A = np.diag([1.0, 10.0])
g1, g2 = np.meshgrid(np.linspace(-1.3, 1.3, 200), np.linspace(-1.3, 1.3, 200)); Z = 0.5*(g1**2 + 10*g2**2)
F, axs = plt.subplots(1, 3, figsize=(6.6, 2.4), sharey=True)
for ax, eta, c in zip(axs, [0.05, 0.18, 0.199], [GREEN, BLUE, RED]):
    ax.contour(g1, g2, Z, levels=12, colors=GRAY, linewidths=0.5)
    w = np.array([1.0, 1.0]); P = [w]
    for _ in range(40): w = w - eta*(A @ w); P.append(w)
    P = np.array(P); ax.plot(P[:, 0], P[:, 1], "o-", ms=2, lw=0.9, color=c)
    ax.set_title(f"$\\eta={eta}$", fontsize=9); ax.set_aspect("equal"); ax.set_xticks([-1, 0, 1])
F.tight_layout(); save(F, "appE_lr")

rng = np.random.default_rng(3); n = 300
x0 = rng.normal([-1.0, -1.0], 1.0, size=(n//2, 2)); x1 = rng.normal([1.5, 1.2], 1.0, size=(n//2, 2))
w = np.array([-0.9937, 2.4938, 1.9173])
F, ax = fig(4.8, 3.6)
ax.scatter(x0[:, 0], x0[:, 1], s=8, color=BLUE, label="class 0"); ax.scatter(x1[:, 0], x1[:, 1], s=8, color=ORANGE, marker="^", label="class 1")
gx, gy = np.meshgrid(np.linspace(-4.5, 5, 200), np.linspace(-4.5, 5, 200)); P = 1/(1 + np.exp(-(w[0] + w[1]*gx + w[2]*gy)))
cs = ax.contour(gx, gy, P, levels=[0.1, 0.5, 0.9], colors=["gray", "black", "gray"], linewidths=[0.8, 1.6, 0.8], linestyles=["--", "-", "--"])
ax.clabel(cs, fmt={0.1: "p=0.1", 0.5: "p=0.5", 0.9: "p=0.9"}, fontsize=7)
ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$"); ax.legend(fontsize=8, loc="upper left"); save(F, "appE_logistic")

rng = np.random.default_rng(4); n = 500; t = rng.normal(0, 3, n)
d = np.column_stack([t + rng.normal(0, 0.5, n), 0.6*t + rng.normal(0, 0.5, n)]); mu = d.mean(0)
U, s, Vt = np.linalg.svd(d - mu, full_matrices=False); sd = s/np.sqrt(n - 1)
F, ax = fig(4.8, 3.4)
ax.scatter(d[:, 0], d[:, 1], s=5, color=GRAY, alpha=0.6)
for k, c in zip(range(2), [RED, BLUE]):
    ax.annotate("", xy=mu + 2*sd[k]*Vt[k], xytext=mu, arrowprops=dict(arrowstyle="-|>", color=c, lw=2))
    ax.text(*(mu + 2*sd[k]*Vt[k] + [0.3, 0.2 if k == 0 else -0.9]), f"PC{k+1}", color=c, fontsize=9)
ax.set_aspect("equal"); ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$"); save(F, "appE_pca")

rng = np.random.default_rng(5); ct = np.array([[0, 0], [5, 1], [2, 5]]); pts = np.vstack([c + rng.normal(0, 0.9, (100, 2)) for c in ct])
C = pts[[0, 1, 2]].copy(); F, axs = plt.subplots(1, 4, figsize=(6.6, 1.95), sharey=True)
cols = np.array([BLUE, ORANGE, GREEN])
for i, ax in enumerate(axs):
    lab = np.argmin(((pts[:, None, :] - C[None])**2).sum(2), 1)
    ax.scatter(pts[:, 0], pts[:, 1], s=3, c=cols[lab]); ax.plot(C[:, 0], C[:, 1], "kX", ms=8)
    ax.set_title(f"iteration {i+1}", fontsize=8); ax.set_xticks([]); ax.set_yticks([]); ax.set_aspect("equal")
    C = np.array([pts[lab == j].mean(0) for j in range(3)])
F.tight_layout(); save(F, "appE_kmeans")

rng = np.random.default_rng(6); x = np.linspace(-np.pi, np.pi, 64)[:, None]; y = np.sin(x); H = 16
W1, b1 = rng.normal(0, 1, (1, H)), np.zeros(H); W2, b2 = rng.normal(0, 0.5, (H, 1)), np.zeros(1)
params = [W1, b1, W2, b2]; m = [np.zeros_like(p) for p in params]; hist = []; snaps = {}
for step in range(1, 5001):
    h = np.tanh(x @ params[0] + params[1]); out = h @ params[2] + params[3]; e = out - y; hist.append(np.mean(e**2))
    if step in (1, 100, 5000): snaps[step] = out.ravel().copy()
    d_out = 2*e/len(x); gW2, gb2 = h.T @ d_out, d_out.sum(0); dh = (d_out @ params[2].T)*(1 - h**2); gW1, gb1 = x.T @ dh, dh.sum(0)
    for p, gp, mp in zip(params, (gW1, gb1, gW2, gb2), m): mp *= 0.9; mp += gp; p -= 0.02*mp
F, axs = plt.subplots(1, 2, figsize=(6.4, 2.7))
axs[0].plot(x, y, "k", lw=2, label="$\\sin x$")
for s_, c in zip((1, 100, 5000), (RED, ORANGE, BLUE)): axs[0].plot(x, snaps[s_], "--", color=c, label=f"after {s_} steps")
axs[0].legend(fontsize=7); axs[0].set_xlabel("$x$")
axs[1].semilogy(hist, color=PURPLE); axs[1].set_xlabel("training step"); axs[1].set_ylabel("mean squared error")
F.tight_layout(); save(F, "appE_nn")

# network diagram is drawn in TikZ in the text
