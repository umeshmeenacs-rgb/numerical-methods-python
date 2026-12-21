# Program C.4: Finding hidden frequencies in a noisy signal
import numpy as np

rng = np.random.default_rng(4)
fs = 1000                                  # samples per second
t = np.arange(0, 1, 1 / fs)
signal = 1.0 * np.sin(2 * np.pi * 50 * t) + 0.5 * np.sin(2 * np.pi * 120 * t)
noisy = signal + rng.normal(0, 1.0, t.size)
X = np.fft.rfft(noisy)
freq = np.fft.rfftfreq(t.size, 1 / fs)
amp = 2 * np.abs(X) / t.size
top = np.argsort(amp)[::-1][:4]
for i in sorted(top, key=lambda i: -amp[i]):
    print(f"frequency {freq[i]:6.1f} Hz, amplitude {amp[i]:.3f}")
print("The two true tones (50 Hz, amplitude 1; 120 Hz, amplitude 0.5) stand out above the noise.")
