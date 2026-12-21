import numpy as np
import matplotlib.pyplot as plt
from style import fig, save, BLUE, ORANGE, GREEN, RED, GRAY, PURPLE, COLORS

x = np.linspace(0, 2*np.pi, 2000); sq = np.where(x < np.pi, 1, -1)
F, ax = fig(5.6, 3.0); ax.plot(x, sq, color="black", lw=1.2, label="square wave")
for M, c in zip([1, 3, 9, 29], COLORS):
    s = sum(4/(n*np.pi)*np.sin(n*x) for n in range(1, M+1, 2)); ax.plot(x, s, color=c, lw=1, label=f"terms up to $n={M}$")
ax.set_xlabel("$x$"); ax.legend(fontsize=7, loc="lower left"); ax.annotate("Gibbs overshoot (about 9%)", xy=(0.12, 1.17), xytext=(1.0, 1.45), fontsize=8, arrowprops=dict(arrowstyle="->"))
ax.set_ylim(-1.6, 1.7); save(F, "appC_square")

t = np.linspace(0, 1, 1000); parts = [(1, 3, 1.0), (2, 7, 0.5), (3, 15, 0.3)]
F, axs = plt.subplots(4, 1, figsize=(5.6, 4.2), sharex=True); total = 0
for ax, (i, f, a) in zip(axs, parts):
    y = a*np.sin(2*np.pi*f*t); total = total + y; ax.plot(t, y, color=COLORS[i-1]); ax.set_ylabel(f"{f} Hz", fontsize=8); ax.set_yticks([])
axs[3].plot(t, total, color="black"); axs[3].set_ylabel("sum", fontsize=8); axs[3].set_yticks([]); axs[3].set_xlabel("time (s)")
F.tight_layout(); save(F, "appC_components")

rng = np.random.default_rng(4); fs = 1000; tt = np.arange(0, 1, 1/fs)
sig = np.sin(2*np.pi*50*tt) + 0.5*np.sin(2*np.pi*120*tt); noisy = sig + rng.normal(0, 1, tt.size)
X = np.fft.rfft(noisy); fr = np.fft.rfftfreq(tt.size, 1/fs)
F, axs = plt.subplots(2, 1, figsize=(5.6, 3.8))
axs[0].plot(tt[:200], noisy[:200], lw=0.8, color=GRAY, label="noisy signal"); axs[0].plot(tt[:200], sig[:200], color=BLUE, lw=1.2, label="hidden signal")
axs[0].set_xlabel("time (s)"); axs[0].legend(fontsize=7, loc="upper right")
axs[1].plot(fr, 2*np.abs(X)/tt.size, color=PURPLE, lw=0.8); axs[1].set_xlabel("frequency (Hz)"); axs[1].set_ylabel("amplitude")
for f0 in (50, 120): axs[1].annotate(f"{f0} Hz", (f0, 2*np.abs(X[f0])/tt.size), xytext=(f0 + 25, 0.9 if f0 == 50 else 0.6), fontsize=8, arrowprops=dict(arrowstyle="->"))
F.tight_layout(); save(F, "appC_spectrum")

rng = np.random.default_rng(5); t = np.linspace(0, 1, 1000, endpoint=False); clean = np.sin(2*np.pi*3*t) + 0.4*np.sin(2*np.pi*7*t); noisy = clean + rng.normal(0, 0.4, t.size)
X = np.fft.rfft(noisy); fr = np.fft.rfftfreq(t.size, t[1] - t[0]); filt = np.fft.irfft(np.where(fr <= 10, X, 0), n=t.size)
F, ax = fig(5.6, 2.9)
ax.plot(t, noisy, color=GRAY, lw=0.6, label="noisy"); ax.plot(t, clean, color="black", lw=1.5, label="clean"); ax.plot(t, filt, "--", color=ORANGE, lw=1.5, label="filtered (keep $\\leq$ 10 Hz)")
ax.set_xlabel("time (s)"); ax.legend(fontsize=7, loc="upper right"); save(F, "appC_filter")

F, ax = fig(5.6, 2.7); tt = np.linspace(0, 1, 2000)
ax.plot(tt, np.sin(2*np.pi*9*tt), color=GRAY, lw=1, label="true signal, 9 Hz")
ts = np.arange(0, 1.0001, 0.1); ax.plot(ts, np.sin(2*np.pi*9*ts), "o", color=RED, label="samples at 10 Hz")
ax.plot(tt, -np.sin(2*np.pi*1*tt), "--", color=RED, lw=1.2, label="what the samples suggest: 1 Hz")
ax.set_xlabel("time (s)"); ax.legend(fontsize=7, loc="lower left"); save(F, "appC_alias")

N = 2.0**np.arange(4, 21)
F, ax = fig(5.0, 2.9); ax.loglog(N, N**2, label="direct DFT, $N^2$"); ax.loglog(N, N*np.log2(N), label="FFT, $N\\log_2N$")
ax.set_xlabel("number of samples $N$"); ax.set_ylabel("operations"); ax.legend(fontsize=8); save(F, "appC_cost")
