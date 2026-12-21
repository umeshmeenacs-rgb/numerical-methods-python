# Program 10.9: The SIR epidemic model solved with scipy.integrate.solve_ivp
import numpy as np
from scipy.integrate import solve_ivp

N = 1_000_000
beta, gamma = 0.3, 0.1            # infection and recovery rates per day (R0 = 3)
def sir(t, u):
    S, I, R = u
    new_inf = beta * S * I / N
    return [-new_inf, new_inf - gamma * I, gamma * I]

sol = solve_ivp(sir, [0, 200], [N - 10, 10, 0], t_eval=np.arange(0, 201), rtol=1e-8)
S, I, R = sol.y
peak = int(np.argmax(I))
print(f"R0 = beta/gamma = {beta / gamma:.1f}")
print(f"Peak of infection on day {peak} with {I[peak]:,.0f} people ill at once")
print(f"People never infected by day 200: {S[-1]:,.0f} ({S[-1] / N:.1%})")
