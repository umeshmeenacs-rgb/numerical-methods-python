# Program 3.17: Graeffe's root-squaring method for all real roots of a polynomial
import numpy as np

def graeffe_step(a):
    """Coefficients of the polynomial whose roots are the squares of the roots of a."""
    n = len(a) - 1
    b = np.zeros(n + 1)
    for k in range(n + 1):
        s = a[k]**2
        for j in range(1, min(k, n - k) + 1):
            s += 2 * (-1)**j * a[k - j] * a[k + j]
        b[k] = (-1)**k * s
    return b

a = np.array([1., -6., 11., -6.])      # (x-1)(x-2)(x-3)
for m in range(1, 6):
    a = graeffe_step(a)
    p = 2**m
    roots = [abs(a[k] / a[k - 1])**(1 / p) for k in range(1, 4)]
    print(f"after {m} squarings: |roots| ~ " + ", ".join(f"{v:.6f}" for v in roots))
