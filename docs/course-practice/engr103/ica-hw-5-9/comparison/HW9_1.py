'''
For: Tong Su
Date: 2026-12-03
ENGR 103 - HW 9-1 | Prepared with ChatGPT for review.
Source: L09 Engineering Applications, pp. 6-8.
'''
import numpy as np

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
B = np.array([V1, 0, -V2, V3])
C = np.linalg.solve(A, B)
for index, current in enumerate(C, 1):
    print(f"Mesh I{index}: {current:.3f} A")

branch = {"R1": C[0], "R2": C[0] - C[1],
          "R3": C[0] - C[2], "R4": C[1] - C[2],
          "R5": C[1], "R6": C[2] - C[3],
          "R7": C[1] - C[3], "R8": C[3]}
for name, current in branch.items():
    print(f"{name} current (signed in mesh direction): {current:+.3f} A")
