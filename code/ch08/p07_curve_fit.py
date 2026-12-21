# Program 8.7: Nonlinear least squares with scipy.optimize.curve_fit
# Logistic growth N(t) = K / (1 + exp(-r (t - t0))), synthetic data with noise
import numpy as np
from scipy.optimize import curve_fit

def logistic(t, K, r, t0):
    return K / (1 + np.exp(-r * (t - t0)))

rng = np.random.default_rng(11)
t = np.arange(0, 21, dtype=float)
N = logistic(t, 1000, 0.6, 10) + rng.normal(0, 20, t.size)
params, cov = curve_fit(logistic, t, N, p0=[N.max(), 0.5, 10])
err = np.sqrt(np.diag(cov))
for name, v, e in zip(["K (capacity)", "r (rate)", "t0 (midpoint)"], params, err):
    print(f"{name:14s} = {v:9.4f} +/- {e:.4f}")
print("True values used to make the data: K = 1000, r = 0.6, t0 = 10")
