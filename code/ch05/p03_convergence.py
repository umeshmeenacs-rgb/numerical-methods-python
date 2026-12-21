# Program 5.3: When do Jacobi and Gauss-Seidel converge?
import numpy as np

def diagonally_dominant(A):
    d = np.abs(np.diag(A))
    off = np.sum(np.abs(A), axis=1) - d
    return bool(np.all(d > off))

def spectral_radii(A):
    D = np.diagflat(np.diag(A))
    L = np.tril(A, -1)
    U = np.triu(A, 1)
    TJ = -np.linalg.solve(D, L + U)          # Jacobi iteration matrix
    TGS = -np.linalg.solve(D + L, U)         # Gauss-Seidel iteration matrix
    rho = lambda T: max(abs(np.linalg.eigvals(T)))
    return rho(TJ), rho(TGS)

for name, A in [("good order", np.array([[10., 1., 1.], [2., 10., 1.], [2., 2., 10.]])),
                ("bad order ", np.array([[2., 10., 1.], [10., 1., 1.], [2., 2., 10.]]))]:
    rj, rg = spectral_radii(A)
    print(f"{name}: diagonally dominant = {diagonally_dominant(A)!s:5}, "
          f"rho(Jacobi) = {rj:.4f}, rho(Gauss-Seidel) = {rg:.4f}")

# Iterations needed to reduce the error by 10^-6 are about -6 / log10(rho)
rj, rg = spectral_radii(np.array([[10., 1., 1.], [2., 10., 1.], [2., 2., 10.]]))
print(f"Predicted iterations for 6 digits: Jacobi ~ {-6 / np.log10(rj):.1f}, "
      f"Gauss-Seidel ~ {-6 / np.log10(rg):.1f}")
