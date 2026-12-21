# Program E.5: k-means clustering - an iterative method like Gauss-Seidel
import numpy as np

rng = np.random.default_rng(5)
centres_true = np.array([[0, 0], [5, 1], [2, 5]])
pts = np.vstack([c + rng.normal(0, 0.9, (100, 2)) for c in centres_true])
C = pts[[0, 1, 2]].copy()                       # three starting centres taken from the data
for it in range(1, 50):
    label = np.argmin(((pts[:, None, :] - C[None])**2).sum(axis=2), axis=1)   # assign
    newC = np.array([pts[label == j].mean(axis=0) for j in range(3)])         # update
    inertia = ((pts - newC[label])**2).sum()
    print(f"iteration {it}: within-cluster sum of squares = {inertia:9.2f}")
    if np.allclose(newC, C): break
    C = newC
print("final centres:"); print(np.round(C[np.argsort(C[:, 0])], 3))
