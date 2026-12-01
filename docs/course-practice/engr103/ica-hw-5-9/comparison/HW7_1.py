# Lecture references (original excerpts and page images are on the study page):
# L07, PDF pages 23, 24, 25.
# L05, PDF pages 5, 9, 12.
# Assignment formulas/parameters: HW 7, p. 1; adapted from ICA 7.1.
# """Tong Su | ENGR 103 ICA 7-1 | Golf handicap differential."""
"""Tong Su | ENGR 103 HW 7-1 | Triangle areas using a loop."""
# from pathlib import Path
from math import radians, sin
import numpy as np


# def hcdcalc(data):
def triarea(AB):
    # """Return (score - course rating) * 113 / slope as a column array."""
    """Return a column of triangle areas for [a,b,included angle deg] rows."""
    # values = np.asarray(data, dtype=float)
    triangles = np.asarray(AB, dtype=float)
    # if values.ndim != 2 or values.shape[1] != 3 or np.any(values[:, 1] <= 0):
    if triangles.ndim != 2 or triangles.shape[1] != 3:
        # raise ValueError("Provide rows [rating, slope, score] with positive slopes.")
        raise ValueError("Each row must contain [a, b, included angle in degrees].")
    results = []
    for a, b, angle in triangles:
        results.append([0.5 * a * b * sin(radians(angle))])
    # return ((values[:, 2] - values[:, 0]) * 113 / values[:, 1]).reshape(-1, 1)
    return np.array(results)


if __name__ == "__main__":
    # data = np.loadtxt(Path(__file__).with_name("ENGR103 ICA_07_Golf Handicap Data.csv"),
    #                   delimiter=",", dtype=float)
    AB = np.array([[1, 2, 20], [5, 7, 30], [8, 2, 60], [5, 5, 45]])
    # print("Handicap differentials:\n", np.round(hcdcalc(data), 3))
    print(np.round(triarea(AB), 3))
