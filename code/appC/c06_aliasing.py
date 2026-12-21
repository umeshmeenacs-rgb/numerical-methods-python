# Program C.6: Aliasing - sampling too slowly makes a fast wave look slow
import numpy as np

f_true = 9.0                                  # Hz
for fs in [50, 20, 10, 8]:
    t = np.arange(0, 2, 1 / fs)
    x = np.sin(2 * np.pi * f_true * t)
    X = np.abs(np.fft.rfft(x))
    freq = np.fft.rfftfreq(t.size, 1 / fs)
    print(f"sampling at {fs:2d} Hz (Nyquist limit {fs / 2:4.1f} Hz): apparent frequency {freq[np.argmax(X)]:.1f} Hz")
