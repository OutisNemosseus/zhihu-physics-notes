'''
Name: Tong Su
Date: 2026-11-23
ENGR 103 - ICA 8-2
Write AC voltages to a CSV file and plot the data read back.
'''
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


# Write the labeled voltage columns to CSV (L08, pp. 30-32).
def file_write_csv(filename, t, v1, v2):
    data = pd.DataFrame({'t': t, 'v1': v1, 'v2': v2})
    data.to_csv(filename, index=False)


# Read the CSV columns into NumPy arrays (L08, pp. 34-36).
def file_read_csv(filename):
    data = pd.read_csv(filename)
    return data['t'].to_numpy(), data['v1'].to_numpy(), data['v2'].to_numpy()


# Sample both voltage signals over time (L02, pp. 29, 58).
t = np.linspace(0, 0.1, 41)
v1 = 8 * np.cos(80 * t + np.deg2rad(-35))
v2 = 12 * np.sin(80 * t + np.deg2rad(65))

# Write the data, read it back and check the returned values.
file_write_csv('voltages3.csv', t, v1, v2)
t1, v11, v21 = file_read_csv('voltages3.csv')
assert np.allclose(t, t1) and np.allclose(v1, v11) and np.allclose(v2, v21)


# Plot the original signals alongside the saved data (L03, pp. 28-29, 33).
fig, axs = plt.subplots(1, 2, layout="constrained")
plt.suptitle("ENGR103_ICA8_2", fontweight="bold")

axs[0].plot(t, v1, "r-", lw=2, label=r"$v_1(t) = 8 \cos(80\,t - 35^\circ)$ V")
axs[0].plot(t, v2, "b--", lw=2, label=r"$v_2(t) = 12 \sin(80\,t + 65^\circ)$ V")
axs[0].set_title("AC Voltages (CSV Write)", color="blue", fontweight="bold", fontsize=11)
axs[0].set_xlabel("Time (t) [sec]", color="blue")
axs[0].set_ylabel("Voltage (v) [volts]", color="blue")
axs[0].grid(c="blue", ls=":", lw=0.5)
axs[0].legend(loc="lower right", fontsize=8)

axs[1].plot(t1, v11, "r-", lw=2, label=r"$v_1(t)$ V")
axs[1].plot(t1, v21, "b--", lw=2, label=r"$v_2(t)$ V")
axs[1].set_title("AC Voltages (CSV Read)", color="blue", fontweight="bold", fontsize=11)
axs[1].set_xlabel("Time (t) [sec]", color="blue")
axs[1].set_ylabel("Voltage (v) [volts]", color="blue")
axs[1].grid(c="blue", ls=":", lw=0.5)
axs[1].legend(loc="lower left", fontsize=8)
fig.savefig('ICA8_2.png', dpi=160)
plt.close(fig)
