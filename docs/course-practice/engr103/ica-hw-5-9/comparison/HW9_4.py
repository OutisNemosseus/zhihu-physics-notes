# Lecture references (original excerpts and page images are on the study page):
# L08, PDF pages 35.
# L09, PDF pages 51, 52.
# Assignment formulas/parameters: HW 9, p. 4; adapted from ICA 9.4.
# '''
# For: Tong Su
# Date: 2026-11-30
# ENGR 103 - ICA 9-4 | Prepared with ChatGPT for review.
# Sources: L08 File I_O with Python, p. 35;
# L09 Engineering Applications, pp. 51-52.
# '''
"""ENGR 103 HW 9-4: degree-eight polynomial fit. L08 p.35; L09 pp.51-52."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# import pandas as pd
# # L08, p. 35: pd.read_csv() and column-label indexing; filename adapted.
# df = pd.read_csv(Path(__file__).with_name('ENGR103_ICA_09_X_Y_Position_Data.csv'))
df = pd.read_csv(Path(__file__).with_name("ENGR103_HW_09_X Y Position Data.csv"))
# x = df['x']
x, y = df['x'].to_numpy(), df['y'].to_numpy()
# y = df['y']
# # L09, p. 52, lines 50-62: cubic fit and polynomial evaluation.
# degree = 3
# coefficients = np.polynomial.Polynomial.fit(x, y, degree).convert().coef
# polynomial = np.polynomial.Polynomial(coefficients)
polynomial = np.polynomial.Polynomial.fit(x, y, 8)
# print(f'Polynomial fit: {polynomial}')
y_pred = polynomial(x)
# # L09, p. 52, lines 65-68: coefficient of determination.
# st = np.sum((y-np.mean(y))**2)
# sr = np.sum((y-y_pred)**2)
# r2 = (st-sr)/st
r2 = 1 - np.sum((y-y_pred)**2)/np.sum((y-y.mean())**2)
# print(f'R-squared: {r2}')
print("Degree: 8")
# # L09, p. 51, line 32: dense x grid; evaluate with the p. 52 polynomial.
print("Coefficients (constant through x^8):", polynomial.convert().coef)
print(f"R-squared: {r2:.9f}")
# xfit = np.linspace(min(x), max(x), 200)
xfit = np.linspace(x.min(), x.max(), 500)
# yfit = polynomial(xfit)
# # Plotting added for ICA9_4: show the supplied data and fitted curve.
# fig, ax = plt.subplots(layout='constrained')
fig, ax = plt.subplots(figsize=(8,5), layout="constrained")
# ax.plot(x, y, 'bo', label='Data')
ax.plot(x,y,'bo',label="Supplied CSV data")
# ax.plot(xfit, yfit, 'r-', lw=2, label='Best-fit cubic')
ax.plot(xfit,polynomial(xfit),'r-',label="Degree 8 polynomial")
# ax.set_title('Best-Fit Cubic')
# ax.set_xlabel('x-axis (x) [Units]')
# ax.set_ylabel('y-axis (y) [Units]')
ax.set(xlabel="x [units]",ylabel="y [units]",title="Eighth-degree polynomial fit")
# ax.grid()
ax.grid(); ax.legend()
# ax.legend()
# fig.savefig('ICA9_4.png', dpi=160)
fig.savefig(Path(__file__).with_name("HW9_4.png"),dpi=160)
# plt.show()
