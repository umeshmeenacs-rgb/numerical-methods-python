# Program 5.9: The iteration matrices of Jacobi and Gauss-Seidel
import numpy as np

A = np.array([[4., -1., 0.], [-1., 4., -1.], [0., -1., 4.]])
D = np.diag(np.diag(A)); L = np.tril(A, -1); U = np.triu(A, 1)
TJ = -np.linalg.inv(D) @ (L + U)
TG = -np.linalg.inv(D + L) @ U
np.set_printoptions(precision=4, suppress=True)
print("T_Jacobi =\n", TJ)
print("T_Gauss-Seidel =\n", TG)
rj = max(abs(np.linalg.eigvals(TJ))); rg = max(abs(np.linalg.eigvals(TG)))
print(f"rho(T_J) = {rj:.6f}, rho(T_GS) = {rg:.6f} = rho(T_J)^2 = {rj**2:.6f}")
w = 2 / (1 + np.sqrt(1 - rj**2))
print(f"Best SOR factor 2/(1 + sqrt(1 - rho_J^2)) = {w:.6f}")
