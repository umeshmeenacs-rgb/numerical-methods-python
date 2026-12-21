import numpy as np
from style import fig, save, RED

x = np.linspace(-2, 2, 400)
f, ax = fig()
ax.plot(x, x**3 - x, label=r"$f(x)=x^3-x$")
ax.plot(x, 3*x**2 - 1, "--", label=r"$f'(x)=3x^2-1$")
ax.axhline(0, color="black", lw=0.8)
ax.scatter([-1, 0, 1], [0, 0, 0], color=RED, zorder=3, label="roots of $f$")
ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_ylim(-3, 6); ax.legend()
save(f, "ch01_plot_fx")

months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
temp = [15.2,18.1,23.6,29.4,33.8,34.1,31.0,29.9,29.2,26.0,20.7,16.3]
f, ax = fig(5.6, 2.8)
ax.plot(months, temp, "o-")
ax.set_ylabel(r"Temperature ($^\circ$C)")
save(f, "ch01_temperature")
