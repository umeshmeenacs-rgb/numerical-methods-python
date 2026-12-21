import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import hilbert
from style import fig, save, BLUE, ORANGE, RED

# 1. geometry of 2x2 systems
F, axs = plt.subplots(1, 2, figsize=(6.2, 2.8))
x = np.linspace(-0.5, 2.5, 50)
axs[0].plot(x, 2 - x, label="$x+y=2$"); axs[0].plot(x, x, label="$x-y=0$")
axs[0].set_title("Well-conditioned: lines cross sharply", fontsize=9)
axs[1].plot(x, 2 - x, label="$x+y=2$"); axs[1].plot(x, (2.0001 - x) / 1.0001, "--", label="$x+1.0001y=2.0001$")
axs[1].set_title("Ill-conditioned: lines almost parallel", fontsize=9)
for ax in axs:
    ax.plot(1, 1, "o", color=RED); ax.set_xlabel("$x$"); ax.legend(fontsize=7.5, loc="lower left")
    ax.set_xlim(-0.5, 2.5); ax.set_ylim(-0.5, 2.5)
axs[0].set_ylabel("$y$")
F.tight_layout(); save(F, "ch04_conditioning")

# 2. Hilbert condition numbers
n = np.arange(2, 14)
c = [np.linalg.cond(hilbert(k)) for k in n]
F, ax = fig(5.2, 2.9)
ax.semilogy(n, c, "o-")
ax.axhline(1 / np.finfo(float).eps, color=RED, ls="--", lw=1)
ax.text(2.2, 2.5e16, r"$1/\varepsilon_{\mathrm{mach}}$: all digits lost", color=RED, fontsize=8.5, va="bottom")
ax.set_xlabel("$n$"); ax.set_ylabel(r"$\kappa(H_n)$"); ax.set_ylim(1, 1e20)
save(F, "ch04_hilbert")
