# Lecture references (original excerpts and page images are on the study page):
# L05, PDF pages 5, 9, 12.
# L02, PDF pages 29, 58.
# Assignment formulas/parameters: HW 5, p. 1; adapted from ICA 5.1.
# """Tong Su | ENGR 103 ICA 5-1 | Dot product and angle without np.dot."""
"""Tong Su | ENGR 103 HW 5-1 | Distance between polar points."""
# from math import acos, degrees, sqrt
from math import cos, radians, sqrt


# def dotproduct(A, B):
def poldist(ra, theta_a, rb, theta_b):
    # """Return the scalar product and the angle in degrees of two 3D vectors."""
    """Distance for radii ra/rb and angles theta_a/theta_b in degrees."""
    # if len(A) != 3 or len(B) != 3:
    if ra < 0 or rb < 0:
        # raise ValueError("Provide two vectors with exactly three components each.")
        raise ValueError("Polar radii must be nonnegative.")
    # scalar = sum(A[i] * B[i] for i in range(3))
    # norm_a = sqrt(sum(value**2 for value in A))
    # norm_b = sqrt(sum(value**2 for value in B))
    # if norm_a == 0 or norm_b == 0:
        # raise ValueError("The angle is undefined for the zero vector.")
    # cosine = max(-1.0, min(1.0, scalar / (norm_a * norm_b)))
    # return scalar, degrees(acos(cosine))
    return sqrt(ra**2 + rb**2 - 2 * ra * rb * cos(radians(theta_a - theta_b)))


if __name__ == "__main__":
    # product, angle = dotproduct([3, -4, 2], [2, 5, -6])
    # print(f"Dot product: {product}")
    print(f"Distance: {poldist(2, 30, 5, 135):.4f}")
    # print(f"Angle: {angle:.3f} degrees")
