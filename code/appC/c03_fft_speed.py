# Program C.3: Why the FFT matters - N^2 against N log N
import time
import numpy as np

rng = np.random.default_rng(0)
print("     N    matrix DFT (s)    FFT (s)    ratio")
for N in [256, 512, 1024, 2048]:
    x = rng.standard_normal(N)
    n = np.arange(N)
    t0 = time.perf_counter(); F = np.exp(-2j * np.pi * np.outer(n, n) / N); X1 = F @ x; t1 = time.perf_counter() - t0
    t0 = time.perf_counter()
    for _ in range(100): X2 = np.fft.fft(x)
    t2 = (time.perf_counter() - t0) / 100
    print(f"{N:6d}   {t1:13.5f}   {t2:9.6f}   {t1 / t2:7.0f}   same: {np.allclose(X1, X2)}")
print("Operation counts for N = 10^6: N^2 = 1e12, N log2 N = 2e7")
