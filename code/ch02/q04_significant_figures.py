# Program 2.12: Absolute and relative error bounds of results
# Each input is correct to the digits shown, so its error is at most half a unit in the last place.
a, da = 3.142, 0.0005
b, db = 2.71, 0.005
c, dc = 0.0123, 0.00005
print(f"a + b = {a + b:.4f}, absolute error <= {da + db:.4f}")
print(f"a - b = {a - b:.4f}, absolute error <= {da + db:.4f}  (relative {(da + db) / (a - b):.2%})")
rel = da / a + db / b
print(f"a * b = {a * b:.5f}, relative error <= {rel:.5f}, absolute <= {rel * a * b:.5f}")
rel = db / b + dc / c
print(f"b / c = {b / c:.3f}, relative error <= {rel:.5f}, absolute <= {rel * b / c:.3f}")
