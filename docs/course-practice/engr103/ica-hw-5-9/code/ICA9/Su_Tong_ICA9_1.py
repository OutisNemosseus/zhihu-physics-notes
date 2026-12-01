'''
For: Tong Su
Date: 2026-11-30
ENGR 103 - ICA 9-1 | Prepared with ChatGPT for review.
Source: L09 Engineering Applications, pp. 6-8.
'''
import numpy as np

# L09, p. 8: spring constants and masses; g is in m/s^2.
k1, k2, k3 = 500, 800, 400
m1, m2, m3 = 3, 1, 7
g = 9.81

# L09, pp. 6-7: matrix equations and C = np.linalg.solve(A,B).
A = np.array([[k1+k2, -k2, 0],
              [-k2, k2+k3, -k3],
              [0, -k3, k3]])
B = np.array([m1*g, m2*g, m3*g])
C = np.linalg.solve(A, B)

# Added output formatting: convert meters to centimeters (L09, p. 8).
print(f'x1 = {100*C[0]:.1f} cm')
print(f'x2 = {100*C[1]:.1f} cm')
print(f'x3 = {100*C[2]:.1f} cm')
