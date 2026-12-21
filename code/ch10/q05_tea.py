# Program 10.16: The cup of tea - from model to answer
# T' = -k (T - 25), T(0) = 90. A thermometer reads 75 C after 5 minutes.
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp

k = -np.log((75 - 25) / (90 - 25)) / 5          # from the one measurement
print(f"estimated cooling constant k = {k:.5f} per minute")
sol = solve_ivp(lambda t, T: -k * (T - 25), [0, 60], [90.0], dense_output=True, rtol=1e-10)
t60 = brentq(lambda t: sol.sol(t)[0] - 60, 0, 60)
print(f"numerical: tea reaches 60 C after {t60:.3f} minutes")
print(f"exact    : t = ln(65/35)/k = {np.log(65 / 35) / k:.3f} minutes")
