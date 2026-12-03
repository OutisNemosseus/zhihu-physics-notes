'''
For: Tong Su
Date: 2026-12-03
ENGR 103 - HW 9-4 | Prepared with ChatGPT for review.
Sources: L08 File I_O with Python, p. 35;
L09 Engineering Applications, pp. 51-52.
'''
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# L08, p. 35: pd.read_csv() and column-label indexing; filename adapted.
# df = pd.read_csv(Path(__file__).with_name('ENGR103_ICA_09_X_Y_Position_Data.csv'))
df = pd.read_csv(Path(__file__).with_name('ENGR103_HW_09_X Y Position Data.csv'))
x = df['x']
y = df['y']

# L09, p. 52, lines 50-62: polynomial fit and polynomial evaluation.
# degree = 3
degree = 8
coefficients = np.polynomial.Polynomial.fit(x, y, degree).convert().coef
polynomial = np.polynomial.Polynomial(coefficients)
print(f'Polynomial fit: {polynomial}')
y_pred = polynomial(x)

# L09, p. 52, lines 65-68: coefficient of determination.
st = np.sum((y-np.mean(y))**2)
sr = np.sum((y-y_pred)**2)
r2 = (st-sr)/st
print(f'R-squared: {r2}')

# L09, p. 51, line 32: dense x grid; evaluate with the p. 52 polynomial.
xfit = np.linspace(min(x), max(x), 200)
yfit = polynomial(xfit)

# Plotting added for HW9_4: show the supplied data and fitted curve.
fig, ax = plt.subplots(layout='constrained')
ax.plot(x, y, 'bo', label='Data')
ax.plot(xfit, yfit, 'r-', lw=2, label='Best-fit degree 8')
ax.set_title('Best-Fit Degree 8')
ax.set_xlabel('x-axis (x) [Units]')
ax.set_ylabel('y-axis (y) [Units]')
ax.grid()
ax.legend()
fig.savefig('HW9_4.png', dpi=160)
plt.show()
