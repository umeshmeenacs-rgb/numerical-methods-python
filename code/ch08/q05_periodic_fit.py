# Program 8.13: Fitting a periodic model T = c0 + c1 cos(2 pi m/12) + c2 sin(2 pi m/12)
import numpy as np

m = np.arange(12.)
T = np.array([15.2, 18.1, 23.6, 29.4, 33.8, 34.1, 31.0, 29.9, 29.2, 26.0, 20.7, 16.3])  # Chapter 1 data
A = np.column_stack([np.ones(12), np.cos(2 * np.pi * m / 12), np.sin(2 * np.pi * m / 12)])
c, *_ = np.linalg.lstsq(A, T, rcond=None)
amp = np.hypot(c[1], c[2])
peak = (np.degrees(np.arctan2(c[2], c[1])) % 360) / 30         # month index of the peak
print(f"T = {c[0]:.3f} + {c[1]:.3f} cos + {c[2]:.3f} sin")
print(f"mean = {c[0]:.2f} C, amplitude = {amp:.2f} C, warmest about month index {peak:.2f} (0 = Jan)")
r = T - A @ c
print(f"RMSE = {np.sqrt(np.mean(r**2)):.3f} C, R^2 = {1 - (r**2).sum() / ((T - T.mean())**2).sum():.4f}")
