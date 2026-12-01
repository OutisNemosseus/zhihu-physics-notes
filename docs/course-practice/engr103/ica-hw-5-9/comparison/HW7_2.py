# Lecture references (original excerpts and page images are on the study page):
# L07, PDF pages 29.
# Assignment formulas/parameters: HW 7, p. 2; adapted from ICA 7.2.
# """Tong Su | ENGR 103 ICA 7-2 | Build matrix using nested loops."""
"""Tong Su | ENGR 103 HW 7-2 | Symmetric Pascal matrices."""
import numpy as np


# def rowcol(R, C):
def pasm(n):
    # """Entry (i,j) = i**j/(i+j), with row/column indices starting at 1."""
    """Return an n-by-n Pascal matrix with ones on top row and left column."""
    # if not isinstance(R, int) or not isinstance(C, int) or R < 1 or C < 1:
    if not isinstance(n, int) or n < 1:
        # raise ValueError("R and C must be positive integers.")
        raise ValueError("n must be a positive integer.")
    # matrix = np.empty((R, C))
    result = np.ones((n, n), dtype=object)
    # for i in range(1, R + 1):
    for row in range(1, n):
        # for j in range(1, C + 1):
        for col in range(1, n):
            # matrix[i - 1, j - 1] = i**j / (i + j)
            result[row, col] = result[row - 1, col] + result[row, col - 1]
    # return matrix
    return result


if __name__ == "__main__":
    # print(np.round(rowcol(5, 5), 2))
    print("4 x 4:\n", pasm(4))
    print("7 x 7:\n", pasm(7))
