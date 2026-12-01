# Lecture references (original excerpts and page images are on the study page):
# L05, PDF pages 5, 9, 12.
# L02, PDF pages 29, 58.
# Assignment formulas/parameters: HW 5, p. 1; adapted from ICA 5.1.
"""Tong Su | ENGR 103 HW 5-1 | Distance between polar points."""
from math import cos, radians, sqrt


def poldist(ra, theta_a, rb, theta_b):
    """Distance for radii ra/rb and angles theta_a/theta_b in degrees."""
    if ra < 0 or rb < 0:
        raise ValueError("Polar radii must be nonnegative.")
    return sqrt(ra**2 + rb**2 - 2 * ra * rb * cos(radians(theta_a - theta_b)))


if __name__ == "__main__":
    print(f"Distance: {poldist(2, 30, 5, 135):.4f}")
