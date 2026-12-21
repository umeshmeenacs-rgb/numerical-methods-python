import math
import numpy as np
import matplotlib.pyplot as plt
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE, COLORS

x = np.logspace(-6, 6, 300)
F, ax = fig(5.2, 3.0)
ax.loglog(x, np.spacing(x.astype(np.float32)).astype(float), label="float32 (single)")
ax.loglog(x, np.spacing(x), label="float64 (double)")
ax.loglog(x, x*2**-23, ":", color=GRAY, lw=1); ax.loglog(x, x*2**-52, ":", color=GRAY, lw=1)
ax.set_xlabel("magnitude of $x$"); ax.set_ylabel("gap to next number"); ax.legend()
save(F, "ch02_spacing")

n = 200000; s = np.float32(0); c = np.float32(0); sk = np.float32(0); ns, e1, e2 = [], [], []
for i in range(1, n + 1):
    s += np.float32(0.1)
    y = np.float32(0.1) - c; t = sk + y; c = (t - sk) - y; sk = t
    if i % 2000 == 0:
        ns.append(i); e1.append(abs(float(s) - 0.1*i)); e2.append(max(abs(float(sk) - 0.1*i), 1e-9))
F, ax = fig(5.2, 3.0)
ax.plot(ns, e1, label="plain summation"); ax.plot(ns, e2, label="Kahan summation")
ax.set_xlabel("number of additions of 0.1 (float32)"); ax.set_ylabel("absolute error"); ax.legend()
save(F, "ch02_accumulation")

x = np.linspace(-2*np.pi, 2*np.pi, 400)
F, ax = fig(5.6, 3.2)
ax.plot(x, np.sin(x), color="black", lw=2, label=r"$\sin x$")
P = np.zeros_like(x)
for k, c in zip(range(4), COLORS):
    P = P + (-1)**k * x**(2*k+1) / math.factorial(2*k+1)
    ax.plot(x, P, color=c, lw=1.2, label=f"degree {2*k+1}")
ax.set_ylim(-2, 2); ax.set_xlabel("$x$"); ax.legend(fontsize=8, ncol=2, loc="lower left")
save(F, "ch02_taylor_sin")

x = np.linspace(0.01, 0.99, 400); xt = np.linspace(0.05, 1.5, 400)
F, ax = fig(5.2, 3.0)
ax.semilogy(x, 1/np.abs(1 - x), label=r"$f(x)=x/(1-x)$: $\kappa=1/|1-x|$")
ax.semilogy(x, 0.5*np.ones_like(x), label=r"$f(x)=\sqrt{x}$: $\kappa=1/2$")
ax.semilogy(xt, np.abs(xt/(np.cos(xt)**2*np.tan(xt))), label=r"$f(x)=\tan x$: $\kappa=|x/(\sin x\cos x)|$")
ax.set_xlabel("$x$"); ax.set_ylabel(r"condition number $\kappa(x)$"); ax.legend(fontsize=7.5)
save(F, "ch02_condition")

rng = np.random.default_rng(0); r = rng.uniform(9.95, 10.05, 200000); V = 4/3*np.pi*r**3; V0 = 4/3*np.pi*1000
F, ax = fig(5.2, 2.8)
ax.hist(V - V0, bins=60, color=BLUE, alpha=0.8)
for s in (-62.83, 62.83): ax.axvline(s, color=RED, ls="--")
ax.text(40, ax.get_ylim()[1]*0.85, "first-order\nbound", color=RED, fontsize=8)
ax.set_xlabel(r"error in volume (cm$^3$)"); ax.set_ylabel("count")
save(F, "ch02_mc_volume")
