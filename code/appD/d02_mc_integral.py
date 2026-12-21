# Program D.2: Monte Carlo integration with an error estimate
import numpy as np

rng = np.random.default_rng(2)
f = lambda x: np.exp(-x**2)
exact = 0.746824132812427            # integral of exp(-x^2) from 0 to 1
print("      N     estimate     std. error    true error")
for N in [100, 1000, 10_000, 100_000]:
    fx = f(rng.random(N))
    est = fx.mean()
    se = fx.std(ddof=1) / np.sqrt(N)
    print(f"{N:7d}   {est:.6f}   {se:.6f}     {abs(est - exact):.6f}")
print("About 95% of the time the true error is below 2 standard errors.")
