# Program C.2: The discrete Fourier transform as a matrix, checked against np.fft.fft
import numpy as np

N = 8
n = np.arange(N)
F = np.exp(-2j * np.pi * np.outer(n, n) / N)          # DFT matrix
x = np.array([1., 2., 0., -1., 1.5, 0., 2., -0.5])
X = F @ x
Y = np.fft.fft(x)
print(" k        DFT by matrix          np.fft.fft")
for k in range(N):
    print(f"{k:2d}   {X[k].real:8.4f} {X[k].imag:+8.4f}i   {Y[k].real:8.4f} {Y[k].imag:+8.4f}i")
print("inverse gives back x:", np.allclose(np.fft.ifft(X).real, x))
print("Parseval: sum|x|^2 =", round(np.sum(x**2), 6), " sum|X|^2/N =", round(np.sum(abs(X)**2) / N, 6))
