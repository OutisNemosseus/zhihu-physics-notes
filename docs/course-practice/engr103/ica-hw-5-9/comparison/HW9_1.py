# Lecture references (original excerpts and page images are on the study page):
# L09, PDF pages 6, 7, 8.
# Assignment formulas/parameters: HW 9, p. 1; adapted from ICA 9.1.
# '''
# For: Tong Su
# Date: 2026-11-30
# ENGR 103 - ICA 9-1 | Prepared with ChatGPT for review.
# Source: L09 Engineering Applications, pp. 6-8.
# '''
"""Tong Su | ENGR 103 HW 9-1 | Mesh and resistor currents."""
import numpy as np

# # L09, p. 8: spring constants and masses; g is in m/s^2.
# k1, k2, k3 = 500, 800, 400
# m1, m2, m3 = 3, 1, 7
# g = 9.81
# # L09, pp. 6-7: matrix equations and C = np.linalg.solve(A,B).
R1, R2, R3, R4 = 18.0, 10.0, 16.0, 6.0
R5, R6, R7, R8 = 15.0, 8.0, 12.0, 14.0
V1, V2, V3 = 20.0, 12.0, 40.0
# A = np.array([[k1+k2, -k2, 0],
#               [-k2, k2+k3, -k3],
#               [0, -k3, k3]])
A = np.array([[R1 + R2 + R3, -R2, -R3, 0],
              [-R2, R2 + R4 + R5 + R7, -R4, -R7],
              [-R3, -R4, R3 + R4 + R6, -R6],
              [0, -R7, -R6, R6 + R7 + R8]])
# B = np.array([m1*g, m2*g, m3*g])
# C = np.linalg.solve(A, B)
# # Added output formatting: convert meters to centimeters (L09, p. 8).
# print(f'x1 = {100*C[0]:.1f} cm')
# print(f'x2 = {100*C[1]:.1f} cm')
# print(f'x3 = {100*C[2]:.1f} cm')
meshes = np.linalg.solve(A, [V1, 0, -V2, V3])
for index, current in enumerate(meshes, 1):
    print(f"Mesh I{index}: {current:.3f} A")

# For a shared resistor, use the difference in adjacent mesh currents.
branch = {"R1": meshes[0], "R2": meshes[0] - meshes[1],
          "R3": meshes[0] - meshes[2], "R4": meshes[1] - meshes[2],
          "R5": meshes[1], "R6": meshes[2] - meshes[3],
          "R7": meshes[1] - meshes[3], "R8": meshes[3]}
for name, current in branch.items():
    print(f"{name} current (signed in mesh direction): {current:+.3f} A")
