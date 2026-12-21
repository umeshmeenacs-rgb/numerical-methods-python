# Program 12.3: Gradient descent on f(x, y) = x^2 + 10 y^2 and the learning rate
import numpy as np

f = lambda v: v[0]**2 + 10 * v[1]**2
grad = lambda v: np.array([2 * v[0], 20 * v[1]])

def gradient_descent(lr, v0=(10.0, 1.0), tol=1e-6, max_iter=5000):
    v = np.array(v0)
    for k in range(1, max_iter + 1):
        g = grad(v)
        if np.linalg.norm(g) < tol:
            return v, k - 1
        v = v - lr * g
        if np.linalg.norm(v) > 1e10:
            return v, -k                 # diverged
    return v, max_iter

for lr in [0.01, 0.05, 0.09, 0.099, 0.101]:
    v, k = gradient_descent(lr)
    status = f"converged in {k} steps to ({v[0]:.2e}, {v[1]:.2e})" if k > 0 else f"DIVERGED after {-k} steps"
    print(f"learning rate {lr:5.3f}: {status}")
print("Theory: converges only if learning rate < 2 / (largest eigenvalue of the Hessian) = 2/20 = 0.1")
