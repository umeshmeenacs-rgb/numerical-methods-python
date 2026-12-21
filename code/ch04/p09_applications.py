# Program 4.9: Applications - an electrical circuit and a chemical equation
import numpy as np
import sympy as sp

# (a) Mesh currents. Kirchhoff's voltage law around three loops gives
#   15 I1 -  5 I2 -  0 I3 = 30
#   -5 I1 + 20 I2 - 10 I3 =  0
#    0 I1 - 10 I2 + 25 I3 = 15
R = np.array([[15., -5., 0.], [-5., 20., -10.], [0., -10., 25.]])
V = np.array([30., 0., 15.])
I = np.linalg.solve(R, V)
print("(a) Mesh currents (A):", np.round(I, 4))

# (b) Balance  a C3H8 + b O2 -> c CO2 + d H2O
# Atoms of C, H, O on both sides give a homogeneous system M [a b c d]^T = 0
M = sp.Matrix([[3, 0, -1, 0],     # carbon
               [8, 0, 0, -2],     # hydrogen
               [0, 2, -2, -1]])   # oxygen
v = M.nullspace()[0]
v = v / min(abs(t) for t in v if t != 0)
v = v * sp.ilcm(*[t.q for t in v])
print("(b) Coefficients a, b, c, d =", list(v))
