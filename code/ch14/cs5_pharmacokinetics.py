# Case study 5: A medicine in the body - model, simulate, integrate, optimise
# One-compartment model with first-order absorption (illustrative parameters):
#   gut G' = -ka G,  blood C' = ka G / V - ke C;  a 500 mg tablet every tau hours.
import numpy as np
from scipy.integrate import solve_ivp, trapezoid
from scipy.optimize import minimize_scalar

ka, ke, V, dose = 1.2, 0.17, 40.0, 500.0          # 1/h, 1/h, litres, mg

def simulate(tau, days=3):
    t_all, c_all, u = [], [], np.array([dose, 0.0])
    for k in range(int(days * 24 / tau)):
        s = solve_ivp(lambda t, y: [-ka * y[0], ka * y[0] / V - ke * y[1]], [0, tau], u,
                      t_eval=np.linspace(0, tau, 200), rtol=1e-9)
        t_all.append(s.t + k * tau); c_all.append(s.y[1])
        u = s.y[:, -1] + np.array([dose, 0.0])
    return np.concatenate(t_all), np.concatenate(c_all)

t, c = simulate(8)
last = t >= 48
print(f"dosing every 8 h: peak {c[last].max():.2f} mg/L, trough {c[last].min():.2f} mg/L on day 3")
print(f"area under the curve on day 3 (trapezoidal rule): {trapezoid(c[last], t[last]):.1f} mg h/L")
print(f"theory: average level = dose/(V ke tau) = {dose / (V * ke * 8):.2f} mg/L; "
      f"computed average = {trapezoid(c[last], t[last]) / (t[last][-1] - t[last][0]):.2f} mg/L")

# Choose the interval so that the day-3 trough is as close as possible to 4 mg/L
def miss(tau):
    tt, cc = simulate(tau, days=4)
    return (cc[tt >= 72].min() - 4.0)**2
best = minimize_scalar(miss, bounds=(4, 12), method="bounded")
print(f"dosing interval giving a 4 mg/L trough: {best.x:.2f} h")
