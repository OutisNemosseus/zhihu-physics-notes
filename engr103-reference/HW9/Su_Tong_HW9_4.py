# Lecture references (original excerpts and page images are on the study page):
# L08, PDF pages 35.
# L09, PDF pages 51, 52.
# Assignment formulas/parameters: HW 9, p. 4; adapted from ICA 9.4.
"""ENGR 103 HW 9-4: degree-eight polynomial fit. L08 p.35; L09 pp.51-52."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv(Path(__file__).with_name("ENGR103_HW_09_X Y Position Data.csv"))
x, y = df['x'].to_numpy(), df['y'].to_numpy()
polynomial = np.polynomial.Polynomial.fit(x, y, 8)
y_pred = polynomial(x)
r2 = 1 - np.sum((y-y_pred)**2)/np.sum((y-y.mean())**2)
print("Degree: 8")
print("Coefficients (constant through x^8):", polynomial.convert().coef)
print(f"R-squared: {r2:.9f}")
xfit = np.linspace(x.min(), x.max(), 500)
fig, ax = plt.subplots(figsize=(8,5), layout="constrained")
ax.plot(x,y,'bo',label="Supplied CSV data")
ax.plot(xfit,polynomial(xfit),'r-',label="Degree 8 polynomial")
ax.set(xlabel="x [units]",ylabel="y [units]",title="Eighth-degree polynomial fit")
ax.grid(); ax.legend()
fig.savefig(Path(__file__).with_name("HW9_4.png"),dpi=160)
