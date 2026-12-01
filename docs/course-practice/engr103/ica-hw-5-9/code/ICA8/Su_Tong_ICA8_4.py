'''
Name: Tong Su
Date: 2026-11-23
ENGR 103 - ICA 8-4
Write each voltage to a separate Excel sheet and plot both readbacks.
'''
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


# Write one voltage per sheet in the same workbook (L08, pp. 40-41).
def file_write_excel_mult(filename, sheetname1, sheetname2, t, v1, v2):
    data1 = pd.DataFrame({'t': t, 'v1': v1})
    data2 = pd.DataFrame({'t': t, 'v2': v2})
    with pd.ExcelWriter(filename) as writer:
        data1.to_excel(writer, sheet_name=sheetname1, index=False)
        data2.to_excel(writer, sheet_name=sheetname2, index=False)


# Read both sheets and extract the voltage arrays (L08, pp. 43-44; to_numpy() added to return arrays).
def file_read_excel_mult(filename, sheetname1, sheetname2):
    data1 = pd.read_excel(filename, sheet_name=sheetname1)
    data2 = pd.read_excel(filename, sheet_name=sheetname2)
    return data1['t'].to_numpy(), data1['v1'].to_numpy(), data2['v2'].to_numpy()


# Sample both voltage signals over time (L02, pp. 29, 58).
t = np.linspace(0, 0.1, 41)
v1 = 8 * np.cos(80 * t + np.deg2rad(-35))
v2 = 12 * np.sin(80 * t + np.deg2rad(65))

# Write the data, read it back and check the returned values.
file_write_excel_mult('voltages5.xlsx', 'Signal1', 'Signal2', t, v1, v2)
t1, v11, v21 = file_read_excel_mult('voltages5.xlsx', 'Signal1', 'Signal2')
assert np.allclose(t, t1) and np.allclose(v1, v11) and np.allclose(v2, v21)


# Plot the original signals alongside the saved data (L03, pp. 29, 32-33).
fig = plt.figure(constrained_layout=True)
ax1 = plt.subplot(2, 2, (1, 3))
ax2 = plt.subplot(2, 2, 2)
ax3 = plt.subplot(2, 2, 4)
plt.suptitle("ENGR103_ICA8_4", fontweight="bold")

ax1.plot(t, v1, "r-", lw=2, label=r"$v_1(t) = 8 \cos(80\,t - 35^\circ)$ V")
ax1.plot(t, v2, "b--", lw=2, label=r"$v_2(t) = 12 \sin(80\,t + 65^\circ)$ V")
ax1.set_title("AC Voltages (Excel Write)", color="blue", fontweight="bold", fontsize=11)
ax1.set_xlabel("Time (t) [sec]", color="blue")
ax1.set_ylabel("Voltage (v) [volts]", color="blue")
ax1.grid(c="blue", ls=":", lw=0.5)
ax1.legend(loc="lower right", fontsize=8)

ax2.plot(t1, v11, "r-", lw=2, label=r"$v_1(t)$ V")
ax2.set_title("AC Voltages (Excel Read\nvoltages5.xlsx)", color="blue", fontweight="bold", fontsize=11)
ax2.set_xlabel("Time (t) [sec]", color="blue")
ax2.set_ylabel("Voltage (v) [volts]", color="blue")
ax2.grid(c="blue", ls=":", lw=0.5)
ax2.legend(loc="lower right", fontsize=8)

ax3.plot(t1, v21, "b--", lw=2, label=r"$v_2(t)$ V")
ax3.set_title("AC Voltages (Excel Read\nvoltages5.xlsx)", color="blue", fontweight="bold", fontsize=11)
ax3.set_xlabel("Time (t) [sec]", color="blue")
ax3.set_ylabel("Voltage (v) [volts]", color="blue")
ax3.grid(c="blue", ls=":", lw=0.5)
ax3.legend(loc="lower right", fontsize=8)
fig.savefig('ICA8_4.png', dpi=160)
plt.close(fig)
