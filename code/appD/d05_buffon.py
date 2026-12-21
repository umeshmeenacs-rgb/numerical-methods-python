# Program D.5: Buffon's needle - estimating pi from dropped needles (needle length = line spacing = 1)
import numpy as np

rng = np.random.default_rng(5)
N = 1_000_000
centre = rng.uniform(0, 0.5, N)            # distance from the centre to the nearest line
theta = rng.uniform(0, np.pi / 2, N)       # angle with the lines
crosses = np.count_nonzero(centre <= 0.5 * np.sin(theta))
p = crosses / N
print(f"needles dropped: {N}, crossing a line: {crosses}, fraction {p:.5f} (theory 2/pi = {2 / np.pi:.5f})")
print(f"estimate of pi = 2/fraction = {2 / p:.5f}")
