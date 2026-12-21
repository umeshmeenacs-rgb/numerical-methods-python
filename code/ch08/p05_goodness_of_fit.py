# Program 8.5: How good is the fit? Residuals, RMSE and R^2
import numpy as np

def fit_stats(y, yhat, n_params):
    res = y - yhat
    ss_res = (res**2).sum()
    ss_tot = ((y - y.mean())**2).sum()
    r2 = 1 - ss_res / ss_tot
    rmse = np.sqrt(ss_res / len(y))
    std_err = np.sqrt(ss_res / (len(y) - n_params))
    return r2, rmse, std_err

x = np.array([1., 2., 3., 4., 5., 6.])
y = np.array([2.4, 3.1, 4.8, 5.2, 6.9, 7.3])
for deg in [1, 2]:
    p = np.polyfit(x, y, deg)
    r2, rmse, se = fit_stats(y, np.polyval(p, x), deg + 1)
    print(f"degree {deg}: R^2 = {r2:.4f}, RMSE = {rmse:.4f}, standard error = {se:.4f}")
