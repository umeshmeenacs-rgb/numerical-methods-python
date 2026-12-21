# Program 7.13: Piecewise linear interpolation and its error bound h^2/8 max|f''|
import numpy as np

f = np.sin
xx = np.linspace(0, np.pi, 5001)
print("   n      h       max error    bound h^2/8")
for n in [4, 8, 16, 32]:
    x = np.linspace(0, np.pi, n + 1)
    err = np.max(np.abs(np.interp(xx, x, f(x)) - f(xx)))
    h = np.pi / n
    print(f"{n:4d}   {h:.4f}   {err:.3e}    {h * h / 8:.3e}")
