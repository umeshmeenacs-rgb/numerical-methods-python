# Program 1.12: Random numbers - reproducible experiments with a seed
import numpy as np

rng = np.random.default_rng(42)           # the seed makes results repeatable
print("5 uniform numbers in [0, 1):", np.round(rng.random(5), 4))
print("5 normal numbers (mean 0, sd 1):", np.round(rng.normal(0, 1, 5), 4))
print("5 dice throws:", rng.integers(1, 7, 5))
big = rng.normal(50, 10, 100_000)
print(f"100000 normal samples: mean = {big.mean():.3f}, sd = {big.std():.3f}")
