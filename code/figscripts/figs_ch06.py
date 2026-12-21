import numpy as np
import matplotlib.pyplot as plt
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY

A = np.array([[2., 1.], [1., 2.]])
t = np.linspace(0, 2*np.pi, 300)
C = np.vstack([np.cos(t), np.sin(t)])
E = A @ C
F, ax = fig(4.4, 4.0)
ax.plot(C[0], C[1], color=GRAY, lw=1, label="unit circle")
ax.plot(E[0], E[1], color=BLUE, label="its image under $A$")
v1, v2 = np.array([1, 1])/np.sqrt(2), np.array([-1, 1])/np.sqrt(2)
for v, lam, col in [(v1, 3, RED), (v2, 1, GREEN)]:
    ax.annotate("", xy=lam*v, xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=col, lw=2))
    ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=col, lw=1, ls="--"))
ax.text(2.2, 2.35, r"$A\mathbf{v}_1=3\mathbf{v}_1$", color=RED)
ax.text(-1.6, 0.95, r"$A\mathbf{v}_2=\mathbf{v}_2$", color=GREEN)
w = np.array([1., 0.]); ax.annotate("", xy=A@w, xytext=(0,0), arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.5))
ax.text(2.05, 0.85, r"$A(1,0)^T$", color=ORANGE)
ax.set_aspect("equal"); ax.set_xlim(-3.3, 3.3); ax.set_ylim(-3.3, 3.3); ax.legend(loc="lower right", fontsize=8)
save(F, "ch06_ellipse")

# power method errors
A3 = np.array([[2., -1., 0.], [-1., 2., -1.], [0., -1., 2.]]); lam1 = 2 + np.sqrt(2)
x = np.array([1., 0., 0.]); e1, e2 = [], []
for k in range(25):
    y = A3 @ x; i = np.argmax(np.abs(y)); lam = y[i]/x[i]; x = y/y[i]
    e1.append(abs(lam - lam1)); e2.append(abs((x@A3@x)/(x@x) - lam1))
F, ax = fig(5.2, 2.9)
ax.semilogy(range(1, 26), e1, "o-", ms=3, label="ratio estimate")
ax.semilogy(range(1, 26), e2, "s-", ms=3, label="Rayleigh quotient")
k = np.arange(1, 26)
ax.semilogy(k, 2*(2/lam1)**(2*k), "--", color=GRAY, lw=1, label=r"$(\lambda_2/\lambda_1)^{2k}$")
ax.set_xlabel("iteration $k$"); ax.set_ylabel("error in $\\lambda_1$"); ax.legend(fontsize=8)
save(F, "ch06_power_conv")

# PCA
rng = np.random.default_rng(7); n = 200
h = rng.normal(165, 8, n); w = 0.9*(h-165) + rng.normal(60, 4, n)
X = np.column_stack([h, w]); m = X.mean(0); Xc = X - m
vals, vecs = np.linalg.eigh(Xc.T @ Xc/(n-1)); o = np.argsort(vals)[::-1]; vals, vecs = vals[o], vecs[:, o]
F, ax = fig(4.6, 3.6)
ax.scatter(h, w, s=8, alpha=0.5, color=BLUE)
for j, col in [(0, RED), (1, GREEN)]:
    d = vecs[:, j]*2*np.sqrt(vals[j])
    ax.annotate("", xy=m+d, xytext=m, arrowprops=dict(arrowstyle="->", color=col, lw=2))
ax.text(m[0]+15, m[1]+16, "1st principal axis", color=RED, fontsize=8.5)
ax.set_xlabel("height (cm)"); ax.set_ylabel("weight (kg)"); ax.set_aspect("equal")
save(F, "ch06_pca")
