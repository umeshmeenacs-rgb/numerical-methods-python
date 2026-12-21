import math
import numpy as np
from style import fig, save, BLUE, ORANGE, RED, GREEN

# Taylor error for e^1
n = np.arange(0, 13)
err, bound, s = [], [], 0.0
for k in n:
    s += 1 / math.factorial(k)
    err.append(abs(math.e - s)); bound.append(math.e / math.factorial(k + 1))
f, ax = fig(5.4, 3.0)
ax.semilogy(n, err, "o-", label="actual error")
ax.semilogy(n, bound, "s--", label=r"bound $e/(n+1)!$")
ax.set_xlabel("number of terms used, $n$"); ax.set_ylabel("error"); ax.legend()
save(f, "ch02_taylor_error")

# Cancellation
x = np.logspace(-9, -1, 400)
naive = (1 - np.cos(x)) / x**2
stable = 2 * np.sin(x / 2)**2 / x**2
f, ax = fig(5.4, 3.0)
ax.semilogx(x, naive, label=r"naive $(1-\cos x)/x^2$", color=RED, lw=1.0)
ax.semilogx(x, stable, label=r"stable $2\sin^2(x/2)/x^2$", color=BLUE, lw=2)
ax.set_xlabel("$x$"); ax.set_ylim(-0.1, 1.1); ax.legend(loc="lower right")
save(f, "ch02_cancellation")

# Recurrence
N = 20
fw = [1 - 1 / math.e]
for k in range(1, N + 1): fw.append(1 - k * fw[-1])
g = 0.0
for k in range(40, N, -1): g = (1 - g) / k
bw = [0.0] * (N + 1); bw[N] = g
for k in range(N, 0, -1): bw[k - 1] = (1 - bw[k]) / k
f, ax = fig(5.4, 3.0)
ax.plot(range(N + 1), fw, "o-", color=RED, label="forward (unstable)")
ax.plot(range(N + 1), bw, "s-", color=BLUE, label="backward (stable)")
ax.set_ylim(-0.6, 1.0); ax.set_xlabel("$n$"); ax.set_ylabel("$I_n$"); ax.legend()
save(f, "ch02_recurrence")

# Toy floating point system: numbers (1.b1b2b3)_2 * 2^e, e = -1..2
vals = sorted({(1 + m / 8) * 2.0**e for e in range(-1, 3) for m in range(8)})
f, ax = fig(5.8, 1.3)
ax.axhline(0, color="black", lw=0.8)
ax.vlines(vals, -0.3, 0.3, color=BLUE)
ax.set_xticks([0.5, 1, 2, 4, 8], ["0.5", "1", "2", "4", "8"])
ax.set_ylim(-0.5, 0.5); ax.set_yticks([]); ax.grid(False)
ax.spines["left"].set_visible(False)
ax.set_xlabel("All positive numbers $1.b_1b_2b_3\\times 2^e$, $-1\\leq e\\leq 2$")
save(f, "ch02_float_line")
