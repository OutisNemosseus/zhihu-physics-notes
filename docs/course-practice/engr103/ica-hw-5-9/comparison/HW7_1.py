"""Tong Su | ENGR 103 HW 7-1 | Triangle areas using a loop."""
# L07, PDF pages 23, 24, 25.
# L05, PDF pages 5, 9, 12.
import numpy as np


# def hcdcalc(data):
def triarea(AB):
    """Return a column of triangle areas for [a,b,included angle deg] rows."""
    values = np.asarray(AB, dtype=float)
    if values.ndim != 2 or values.shape[1] != 3:
        raise ValueError("Each row must contain [a, b, included angle in degrees].")
    results = []
    # return ((values[:, 2] - values[:, 0]) * 113 / values[:, 1]).reshape(-1, 1)
    for a, b, angle in values:
        results.append([0.5 * a * b * np.sin(np.deg2rad(angle))])
    return np.array(results)


if __name__ == "__main__":
    AB = np.array([[1, 2, 20], [5, 7, 30], [8, 2, 60], [5, 5, 45]])
    print(np.round(triarea(AB), 3))
