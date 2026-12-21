# Program 1.11: Saving and loading numerical data with CSV files
import numpy as np

x = np.linspace(0, 1, 6)
data = np.column_stack([x, x**2, np.sqrt(x)])
np.savetxt("table.csv", data, delimiter=",", header="x,x^2,sqrt(x)", fmt="%.6f", comments="")
print(open("table.csv").read())

back = np.loadtxt("table.csv", delimiter=",", skiprows=1)
print("Loaded shape:", back.shape, " column sums:", np.round(back.sum(axis=0), 6))
import os; os.remove("table.csv")
