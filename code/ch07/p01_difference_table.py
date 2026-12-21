# Program 7.1: Forward difference table
import numpy as np

def difference_table(y):
    """Return a list of columns: y, delta y, delta^2 y, ..."""
    cols = [np.array(y, dtype=float)]
    while len(cols[-1]) > 1:
        cols.append(np.diff(cols[-1]))
    return cols

def print_table(x, cols):
    header = f"{'x':>6}{'y':>10}" + "".join(f"{'D^' + str(k) + 'y':>10}" for k in range(1, len(cols)))
    print(header)
    for i in range(len(x)):
        row = f"{x[i]:6g}"
        for k, c in enumerate(cols):
            row += f"{c[i]:10g}" if i < len(c) else ""
        print(row)

x = [1, 2, 3, 4, 5, 6]
y = [v**3 for v in x]
print_table(x, difference_table(y))
print("Third differences of a cubic are constant (= 3! h^3 = 6); fourth are zero.")
