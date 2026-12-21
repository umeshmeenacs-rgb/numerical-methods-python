# Program 6.7: PageRank of a tiny web by the power method
import numpy as np

# Links: A->B, A->C, B->C, C->A, D->C
pages = ["A", "B", "C", "D"]
links = {"A": ["B", "C"], "B": ["C"], "C": ["A"], "D": ["C"]}
n = len(pages)
M = np.zeros((n, n))
for j, p in enumerate(pages):
    for q in links[p]:
        M[pages.index(q), j] = 1 / len(links[p])   # column j: where page j sends its vote

d = 0.85                                           # damping factor
G = d * M + (1 - d) / n * np.ones((n, n))          # the "Google matrix"
r = np.ones(n) / n
for k in range(1, 101):
    r_new = G @ r
    if np.abs(r_new - r).sum() < 1e-12:
        break
    r = r_new
print(f"Converged in {k} iterations")
for p, score in sorted(zip(pages, r_new), key=lambda t: -t[1]):
    print(f"  page {p}: {score:.4f}")
vals = np.linalg.eigvals(G)
print("Eigenvalues of G:", np.round(sorted(vals, key=abs, reverse=True), 4))
