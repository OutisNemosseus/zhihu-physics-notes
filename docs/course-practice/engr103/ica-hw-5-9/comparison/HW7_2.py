"""Tong Su | ENGR 103 HW 7-2 | Symmetric Pascal matrices."""
# L07, PDF pages 29.
import numpy as np


# def rowcol(R, C):
def pasm(n):
    """Return an n-by-n Pascal matrix with ones on top row and left column."""
    if not isinstance(n, int) or n < 1:
        raise ValueError("n must be a positive integer.")
    # matrix = np.empty((R, C))
    matrix = np.ones((n, n), dtype=object)
    for i in range(1, n):
        for j in range(1, n):
            # matrix[i - 1, j - 1] = i**j / (i + j)
            matrix[i, j] = matrix[i - 1, j] + matrix[i, j - 1]
    return matrix


if __name__ == "__main__":
    print("4 x 4:\n", pasm(4))
    print("7 x 7:\n", pasm(7))
