# Program C.7: Differentiating a periodic function with the FFT (spectral accuracy)
import numpy as np

for N in [8, 16, 32]:
    x = 2 * np.pi * np.arange(N) / N
    f = np.exp(np.sin(x))
    k = np.fft.fftfreq(N, 1 / N)              # integer wave numbers
    df = np.fft.ifft(1j * k * np.fft.fft(f)).real
    exact = np.cos(x) * np.exp(np.sin(x))
    h = x[1]
    cd = (np.roll(f, -1) - np.roll(f, 1)) / (2 * h)
    print(f"N = {N:2d}: spectral error {np.max(abs(df - exact)):.1e}, central difference error {np.max(abs(cd - exact)):.1e}")
