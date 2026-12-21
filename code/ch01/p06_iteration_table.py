# Program 1.6: A reusable function to print iteration tables, with tests
# Many later programs print a table of iterations. We write the helper once,
# test it, and reuse the idea in every chapter.

def print_table(headers, rows, width=12, digits=6):
    """Print rows of numbers under the given headers, neatly aligned."""
    line = "".join(f"{h:>{width}}" for h in headers)
    print(line)
    print("-" * len(line))
    for row in rows:
        cells = []
        for value in row:
            if isinstance(value, int):
                cells.append(f"{value:>{width}d}")
            else:
                cells.append(f"{value:>{width}.{digits}f}")
        print("".join(cells))


def halve_until(x, tol):
    """Example iteration: keep halving x until it is below tol; return all steps."""
    rows = []
    k = 0
    while x >= tol:
        rows.append((k, x))
        x = x / 2
        k += 1
    return rows


# Simple tests: a function we cannot trust is not yet finished.
assert halve_until(1.0, 0.2) == [(0, 1.0), (1, 0.5), (2, 0.25)]
assert halve_until(0.1, 0.2) == []
print("All tests passed.\n")

print_table(["k", "x_k"], halve_until(1.0, 0.01))
