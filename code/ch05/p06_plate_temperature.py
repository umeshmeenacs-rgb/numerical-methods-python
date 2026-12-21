# Program 5.5: Steady temperature in a square plate by Gauss-Seidel
# The top edge is held at 100 deg C and the other three edges at 0 deg C.
# At each interior grid point the temperature is the average of its four neighbours.
import numpy as np

def plate(n, tol=1e-6, max_iter=20000):
    T = np.zeros((n + 2, n + 2))
    T[0, :] = 100.0                              # top edge
    for k in range(1, max_iter + 1):
        biggest = 0.0
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                new = 0.25 * (T[i-1, j] + T[i+1, j] + T[i, j-1] + T[i, j+1])
                biggest = max(biggest, abs(new - T[i, j]))
                T[i, j] = new
        if biggest < tol:
            return T, k
    return T, max_iter

T, k = plate(3)
print(f"3 x 3 interior points, converged in {k} sweeps:")
print(np.round(T[1:-1, 1:-1], 4))
T, k = plate(19)
print(f"\n19 x 19 interior points: {k} sweeps, centre temperature = {T[10, 10]:.4f} deg C")
print("(The exact centre value for the continuous plate is 25 deg C by symmetry.)")
