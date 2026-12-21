# Program 7.8: Filling missing data with library interpolators
import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator

# Hourly temperature with two missing readings (illustrative data)
hours = np.array([0, 1, 2, 3, 4, 6, 7, 9, 10, 11, 12])
temp = np.array([18.0, 17.4, 16.9, 16.5, 16.2, 17.1, 18.9, 23.4, 25.6, 27.3, 28.4])
missing = np.array([5, 8])
print("Missing hours:", missing)
print("Linear (np.interp):", np.round(np.interp(missing, hours, temp), 3))
print("Cubic spline      :", np.round(CubicSpline(hours, temp)(missing), 3))
print("PCHIP (monotone)  :", np.round(PchipInterpolator(hours, temp)(missing), 3))
