# Program 7.4: Newton's divided difference interpolation (unequal spacing)
import numpy as np

def divided_differences(x, y):
    n = len(x)
    table = np.zeros((n, n))
    table[:, 0] = y
    for k in range(1, n):
        for i in range(n - k):
            table[i, k] = (table[i + 1, k - 1] - table[i, k - 1]) / (x[i + k] - x[i])
    return table

def newton_eval(x, coef, xp):
    """Nested (Horner-like) evaluation of the Newton form."""
    result = coef[-1]
    for k in range(len(coef) - 2, -1, -1):
        result = result * (xp - x[k]) + coef[k]
    return result

x = np.array([5., 7., 11., 13., 17.])
y = np.array([150., 392., 1452., 2366., 5202.])
T = divided_differences(x, y)
print("Divided difference table (row i, column k = f[x_i, ..., x_(i+k)]):")
for i in range(len(x)):
    print(f"{x[i]:5g} " + " ".join(f"{T[i, k]:10.4f}" for k in range(len(x) - i)))
coef = T[0]
print("\nf(9)  =", newton_eval(x, coef, 9.0))
print("The data come from f(x) = x^3 + x^2:", np.allclose(x**3 + x**2, y), "-> f(9) = 810")
