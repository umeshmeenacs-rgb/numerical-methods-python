# Program 8.14: How certain are the fitted coefficients?
import numpy as np

x = np.array([1., 2., 3., 4., 5., 6.])
y = np.array([2.4, 3.1, 4.8, 5.2, 6.9, 7.3])
A = np.column_stack([np.ones_like(x), x])
c, res, *_ = np.linalg.lstsq(A, y, rcond=None)
n, p = A.shape
s2 = res[0] / (n - p)                          # estimated variance of the noise
cov = s2 * np.linalg.inv(A.T @ A)
se = np.sqrt(np.diag(cov))
print(f"a = {c[0]:.4f} +/- {se[0]:.4f}")
print(f"b = {c[1]:.4f} +/- {se[1]:.4f}")
print(f"approximate 95% interval for the slope: [{c[1] - 2.78 * se[1]:.3f}, {c[1] + 2.78 * se[1]:.3f}]  (t = 2.78 for 4 d.o.f.)")
