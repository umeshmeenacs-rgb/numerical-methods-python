# Program 3.10: Horner's scheme and the Birge-Vieta method for polynomial roots
def horner(coeffs, x):
    """Evaluate p(x) and p'(x). coeffs = [a_n, ..., a_1, a_0]."""
    p, dp = coeffs[0], 0.0
    for a in coeffs[1:]:
        dp = dp * x + p
        p = p * x + a
    return p, dp

def birge_vieta(coeffs, x0, tol=1e-10, max_iter=50):
    """Newton's method for a polynomial, using Horner for p and p'."""
    x = x0
    for k in range(1, max_iter + 1):
        p, dp = horner(coeffs, x)
        x_new = x - p / dp
        print(f"  k={k}: x = {x_new:.12f}")
        if abs(x_new - x) < tol:
            return x_new
        x = x_new
    return x

def deflate(coeffs, r):
    """Divide p(x) by (x - r) using synthetic division; return the quotient."""
    q = [coeffs[0]]
    for a in coeffs[1:-1]:
        q.append(q[-1] * r + a)
    return q

coeffs = [1, 0, -2, -5]                 # x^3 + 0x^2 - 2x - 5
print("p(2) and p'(2) by Horner:", horner(coeffs, 2.0))
print("Birge-Vieta from x0 = 2:")
r = birge_vieta(coeffs, 2.0)
q = deflate(coeffs, r)
print("Deflated quadratic coefficients:", [round(c, 6) for c in q])
import numpy as np
print("Its roots (the complex pair):", np.round(np.roots(q), 6))
print("np.roots of the cubic       :", np.round(np.roots(coeffs), 6))
