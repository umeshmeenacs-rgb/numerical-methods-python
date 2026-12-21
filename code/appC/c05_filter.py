# Program C.5: Removing noise by cutting high frequencies (a low-pass filter)
import numpy as np

rng = np.random.default_rng(5)
t = np.linspace(0, 1, 1000, endpoint=False)
clean = np.sin(2 * np.pi * 3 * t) + 0.4 * np.sin(2 * np.pi * 7 * t)
noisy = clean + rng.normal(0, 0.4, t.size)
X = np.fft.rfft(noisy)
freq = np.fft.rfftfreq(t.size, t[1] - t[0])
for cutoff in [5, 10, 20, 50]:
    Y = np.where(freq <= cutoff, X, 0)
    filtered = np.fft.irfft(Y, n=t.size)
    print(f"cut-off {cutoff:3d} Hz: RMS error {np.sqrt(np.mean((filtered - clean)**2)):.4f}"
          f"  (noisy signal: {np.sqrt(np.mean((noisy - clean)**2)):.4f})")
