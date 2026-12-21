# Program 4.14: Vector and matrix norms, and the condition number by hand
import numpy as np

x = np.array([3., -4., 1.])
print("||x||_1 =", np.linalg.norm(x, 1), " ||x||_2 =", round(np.linalg.norm(x), 6),
      " ||x||_inf =", np.linalg.norm(x, np.inf))
A = np.array([[1., -2.], [3., 4.]])
print("||A||_1 (max column sum) =", np.linalg.norm(A, 1))
print("||A||_inf (max row sum)  =", np.linalg.norm(A, np.inf))
print("||A||_F (Frobenius)      =", round(np.linalg.norm(A, 'fro'), 6))
Ainv = np.linalg.inv(A)
print("A^-1 =", Ainv.tolist())
print("cond_inf(A) = ||A|| ||A^-1|| =", np.linalg.norm(A, np.inf) * np.linalg.norm(Ainv, np.inf),
      "  numpy:", np.linalg.cond(A, np.inf))
