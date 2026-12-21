# Program 8.8: Multiple linear regression y = c0 + c1 x1 + c2 x2
# House price (lakh Rs) against area (100 sq ft) and age (years): illustrative data
import numpy as np

area = np.array([8, 10, 12, 9, 15, 11, 14, 7, 13, 16], float)
age = np.array([5, 3, 10, 2, 8, 6, 1, 12, 4, 7], float)
price = np.array([40.5, 52.0, 53.5, 47.0, 70.0, 54.0, 75.5, 30.0, 66.5, 76.0])
A = np.column_stack([np.ones_like(area), area, age])
c, res, rank, sv = np.linalg.lstsq(A, price, rcond=None)
print(f"price = {c[0]:.3f} + {c[1]:.3f} * area - {abs(c[2]):.3f} * age")
pred = A @ c
r2 = 1 - ((price - pred)**2).sum() / ((price - price.mean())**2).sum()
print(f"R^2 = {r2:.4f}")
print(f"Predicted price for area 12, age 5: {c[0] + 12 * c[1] + 5 * c[2]:.2f} lakh")
