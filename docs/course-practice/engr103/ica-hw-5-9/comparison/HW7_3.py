# Lecture references (original excerpts and page images are on the study page):
# L07, PDF pages 34.
# Assignment formulas/parameters: HW 7, p. 2; adapted from ICA 7.3.
# """Tong Su | ENGR 103 ICA 7-3 | Fibonacci sequence as a NumPy array."""
"""Tong Su | ENGR 103 HW 7-3 | Recursive digit sum without loops."""


# import numpy as np
# def fib(n):
def sumdig(num):
    # """Return the first n Fibonacci numbers, beginning 0, 1."""
    """Sum decimal digits of an integer using only recursion and arithmetic."""
    # if not isinstance(n, int) or n < 0:
    if type(num) is not int:
        # raise ValueError("n must be a nonnegative integer.")
        raise TypeError("num must be an integer, not a float or boolean.")
    # values = []
    # for _ in range(n):
        # values.append(0 if not values else 1 if len(values) == 1 else values[-1] + values[-2])
    if num < 0:
        return sumdig(-num)
    if num < 10:
        return num
    # return np.array(values, dtype=object)
    return num % 10 + sumdig(num // 10)


if __name__ == "__main__":
    # print("12 terms:", fib(12))
    print("sumdig(123456) =", sumdig(123456))
    # print("20 terms:", fib(20))
