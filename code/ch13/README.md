# Laboratory Manual (40 experiments)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/umeshmeena/numerical-methods-python/blob/main/notebooks/ch13.ipynb)  <- run every program of this folder in Google Colab (no installation needed)

| No. | Program | File | Expected output |
|---|---|---|---|
| Lab 1 | Absolute, relative and percentage errors; machine epsilon | [lab01_errors.py](lab01_errors.py) | [output](expected_output/lab01_errors.txt) |
| Lab 2 | Sum the Maclaurin series of sin x until the next term is below 1e-10 | [lab02_series.py](lab02_series.py) | [output](expected_output/lab02_series.txt) |
| Lab 3 | Bisection for x^3 - x - 1 = 0 on [1, 2], 4 decimal places | [lab03_bisection.py](lab03_bisection.py) | [output](expected_output/lab03_bisection.txt) |
| Lab 4 | Regula falsi for x e^x - 2 = 0 on [0, 1] | [lab04_regula_falsi.py](lab04_regula_falsi.py) | [output](expected_output/lab04_regula_falsi.txt) |
| Lab 5 | Fixed-point iteration for x = cos x | [lab05_fixed_point.py](lab05_fixed_point.py) | [output](expected_output/lab05_fixed_point.txt) |
| Lab 6 | Newton-Raphson for x^3 - 5x + 3 = 0 starting from x0 = 0.5 | [lab06_newton.py](lab06_newton.py) | [output](expected_output/lab06_newton.txt) |
| Lab 7 | Secant method for x tan x = 1, starting 0.5 and 1.0 | [lab07_secant.py](lab07_secant.py) | [output](expected_output/lab07_secant.txt) |
| Lab 8 | Gauss elimination with partial pivoting | [lab08_gauss_elimination.py](lab08_gauss_elimination.py) | [output](expected_output/lab08_gauss_elimination.txt) |
| Lab 9 | Matrix inverse by Gauss-Jordan | [lab09_gauss_jordan.py](lab09_gauss_jordan.py) | [output](expected_output/lab09_gauss_jordan.txt) |
| Lab 10 | Doolittle LU decomposition and solution | [lab10_lu.py](lab10_lu.py) | [output](expected_output/lab10_lu.txt) |
| Lab 11 | Cholesky factorisation and solution | [lab11_cholesky.py](lab11_cholesky.py) | [output](expected_output/lab11_cholesky.txt) |
| Lab 12 | Jacobi iteration | [lab12_jacobi.py](lab12_jacobi.py) | [output](expected_output/lab12_jacobi.txt) |
| Lab 13 | Gauss-Seidel iteration after reordering for diagonal dominance | [lab13_gauss_seidel.py](lab13_gauss_seidel.py) | [output](expected_output/lab13_gauss_seidel.txt) |
| Lab 14 | Newton's method for x^2 + y^2 = 5, x^2 - y^2 = 3 | [lab14_newton_system.py](lab14_newton_system.py) | [output](expected_output/lab14_newton_system.txt) |
| Lab 15 | Power method for the dominant eigenvalue | [lab15_power_method.py](lab15_power_method.py) | [output](expected_output/lab15_power_method.txt) |
| Lab 16 | All eigenvalues of a symmetric matrix (check with numpy) | [lab16_jacobi_eigen.py](lab16_jacobi_eigen.py) | [output](expected_output/lab16_jacobi_eigen.txt) |
| Lab 17 | Newton's forward and backward interpolation | [lab17_newton_forward.py](lab17_newton_forward.py) | [output](expected_output/lab17_newton_forward.txt) |
| Lab 18 | Lagrange interpolation for unequal spacing | [lab18_lagrange.py](lab18_lagrange.py) | [output](expected_output/lab18_lagrange.txt) |
| Lab 19 | Newton divided differences | [lab19_divided_diff.py](lab19_divided_diff.py) | [output](expected_output/lab19_divided_diff.txt) |
| Lab 20 | Natural cubic spline | [lab20_spline.py](lab20_spline.py) | [output](expected_output/lab20_spline.txt) |
| Lab 21 | Least-squares line and parabola | [lab21_least_squares.py](lab21_least_squares.py) | [output](expected_output/lab21_least_squares.txt) |
| Lab 22 | Fitting y = a e^(bx) | [lab22_exponential_fit.py](lab22_exponential_fit.py) | [output](expected_output/lab22_exponential_fit.txt) |
| Lab 23 | Derivatives from a table (Newton forward) | [lab23_differentiation.py](lab23_differentiation.py) | [output](expected_output/lab23_differentiation.txt) |
| Lab 24 | Trapezoidal, Simpson 1/3 and 3/8 rules for integral of 1/(1+x^2) on [0, 6], h = 1 | [lab24_trap_simpson.py](lab24_trap_simpson.py) | [output](expected_output/lab24_trap_simpson.txt) |
| Lab 25 | Romberg and 3-point Gauss quadrature | [lab25_romberg_gauss.py](lab25_romberg_gauss.py) | [output](expected_output/lab25_romberg_gauss.txt) |
| Lab 26 | Euler and Heun for y' = y - x^2 + 1, y(0) = 0.5, h = 0.2 | [lab26_euler_heun.py](lab26_euler_heun.py) | [output](expected_output/lab26_euler_heun.txt) |
| Lab 27 | RK4 for y' = x + y^2, y(0) = 1, h = 0.1 | [lab27_rk4.py](lab27_rk4.py) | [output](expected_output/lab27_rk4.txt) |
| Lab 28 | Adams-Bashforth-Moulton for y' = x + y, y(0) = 1, h = 0.1 up to x = 0.6 | [lab28_predictor_corrector.py](lab28_predictor_corrector.py) | [output](expected_output/lab28_predictor_corrector.txt) |
| Lab 29 | Finite differences for y'' - 64 y + 10 = 0, y(0) = y(1) = 0, h = 0.25 | [lab29_bvp.py](lab29_bvp.py) | [output](expected_output/lab29_bvp.txt) |
| Lab 30 | Bender-Schmidt for the heat equation, and a linear program | [lab30_heat_lp.py](lab30_heat_lp.py) | [output](expected_output/lab30_heat_lp.txt) |
| Lab 31 | Muller's method for x^3 + 2x^2 + 10x - 20 = 0 (Leonardo of Pisa's equation) | [lab31_muller.py](lab31_muller.py) | [output](expected_output/lab31_muller.txt) |
| Lab 32 | Aitken's delta-squared acceleration of x = exp(-x) | [lab32_aitken.py](lab32_aitken.py) | [output](expected_output/lab32_aitken.txt) |
| Lab 33 | Crout's method for 4x - 2y + z = 11, -2x + 4y - 2z = -16, x - 2y + 4z = 17 | [lab33_crout.py](lab33_crout.py) | [output](expected_output/lab33_crout.txt) |
| Lab 34 | Conjugate gradient for a 4x4 symmetric positive definite system | [lab34_conjugate_gradient.py](lab34_conjugate_gradient.py) | [output](expected_output/lab34_conjugate_gradient.txt) |
| Lab 35 | Gerschgorin discs and deflation for a symmetric matrix | [lab35_gerschgorin_deflation.py](lab35_gerschgorin_deflation.py) | [output](expected_output/lab35_gerschgorin_deflation.txt) |
| Lab 36 | Hermite interpolation of ln x using values and slopes at x = 1 and x = 2 | [lab36_hermite.py](lab36_hermite.py) | [output](expected_output/lab36_hermite.txt) |
| Lab 37 | Ordinary and weighted least-squares lines | [lab37_weighted_fit.py](lab37_weighted_fit.py) | [output](expected_output/lab37_weighted_fit.txt) |
| Lab 38 | Adaptive Simpson integration of 1/(1 + 100 x^2) on [-1, 1] | [lab38_adaptive_simpson.py](lab38_adaptive_simpson.py) | [output](expected_output/lab38_adaptive_simpson.txt) |
| Lab 39 | Midpoint (RK2) and RK4 for y' = y cos x, y(0) = 1 (exact y = exp(sin x)), h = 0.2 | [lab39_midpoint_ode.py](lab39_midpoint_ode.py) | [output](expected_output/lab39_midpoint_ode.txt) |
| Lab 40 | The simplex method: maximise 3x + 5y s.t. x <= 4, 2y <= 12, 3x + 2y <= 18 | [lab40_simplex.py](lab40_simplex.py) | [output](expected_output/lab40_simplex.txt) |

**How to run on your computer:** `python lab01_errors.py` (inside this folder).

[Back to all chapters](../../README.md)
