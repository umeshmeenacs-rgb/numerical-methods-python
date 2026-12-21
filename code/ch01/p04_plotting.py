# Program 1.4: Plotting a function and its derivative with Matplotlib
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-2, 2, 400)
f = x**3 - x            # the function
df = 3 * x**2 - 1       # its derivative

plt.figure(figsize=(6, 3.5))
plt.plot(x, f, label="f(x) = x^3 - x")
plt.plot(x, df, "--", label="f'(x) = 3x^2 - 1")
plt.axhline(0, color="black", linewidth=0.8)
plt.scatter([-1, 0, 1], [0, 0, 0], color="red", zorder=3, label="roots of f")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig("p04_plot.png", dpi=150)   # save to a file
plt.show()                              # show on screen (in Jupyter/Colab)
print("Roots of f where the curve meets the x-axis: -1, 0, 1")
print("f' is zero at x = +/-", round(1 / np.sqrt(3), 4), "(turning points of f)")
