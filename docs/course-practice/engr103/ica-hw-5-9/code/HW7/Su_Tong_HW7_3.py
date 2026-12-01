# Lecture references (original excerpts and page images are on the study page):
# L07, PDF pages 34.
# Assignment formulas/parameters: HW 7, p. 2; adapted from ICA 7.3.
"""Tong Su | ENGR 103 HW 7-3 | Recursive digit sum without loops."""


def sumdig(num):
    """Sum decimal digits of an integer using only recursion and arithmetic."""
    if type(num) is not int:
        raise TypeError("num must be an integer, not a float or boolean.")
    if num < 0:
        return sumdig(-num)
    if num < 10:
        return num
    return num % 10 + sumdig(num // 10)


if __name__ == "__main__":
    print("sumdig(123456) =", sumdig(123456))
