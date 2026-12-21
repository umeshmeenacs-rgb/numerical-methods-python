# Program 8.3: Exponential and power-law fits by taking logarithms
import numpy as np

# Bacteria count (thousands) every hour - illustrative data
t = np.array([0., 1., 2., 3., 4., 5.])
N = np.array([32., 47., 65., 92., 132., 190.])
# N = a e^(b t)  ->  ln N = ln a + b t : a straight line in (t, ln N)
B, A = np.polyfit(t, np.log(N), 1)
a, b = np.exp(A), B
print(f"Exponential fit: N = {a:.3f} e^({b:.4f} t)")
print(f"Doubling time = ln 2 / b = {np.log(2) / b:.3f} hours")

# Power law: y = a x^b  ->  log y = log a + b log x
x = np.array([1., 2., 3., 4., 5.])
y = np.array([0.5, 2.0, 4.5, 8.0, 12.5])
b2, A2 = np.polyfit(np.log(x), np.log(y), 1)
print(f"Power fit: y = {np.exp(A2):.4f} x^{b2:.4f}")
