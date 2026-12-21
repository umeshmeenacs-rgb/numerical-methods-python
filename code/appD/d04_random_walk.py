# Program D.4: Random walks - the average distance grows like sqrt(steps)
import numpy as np

rng = np.random.default_rng(4)
walkers = 5000
steps = rng.choice([-1, 1], size=(walkers, 1000))
pos = np.cumsum(steps, axis=1)
print("  steps   RMS distance   sqrt(steps)")
for n in [10, 100, 400, 1000]:
    rms = np.sqrt(np.mean(pos[:, n - 1]**2))
    print(f"{n:7d}   {rms:12.3f}   {np.sqrt(n):11.3f}")
