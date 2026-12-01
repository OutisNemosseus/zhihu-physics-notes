'''
For: Tong Su
Date: 2026-11-30
ENGR 103 - ICA 9-3 | Prepared with ChatGPT for review.
Source: L09 Engineering Applications, pp. 25-28.
'''
import numpy as np
import matplotlib.pyplot as plt
from scipy import integrate

# L09, p. 26, lines 10-16: drawtrap function from the lecture.
def drawtrap(x, y):
    trap_x = np.array([x[0], x[0]])
    trap_y = np.array([y[0], 0])
    for i in range(len(y)):
        trap_x = np.append(trap_x, [x[i], x[i], x[i]])
        trap_y = np.append(trap_y, [0, y[i], 0])
    return trap_x, trap_y

# L09, p. 26, lines 20 and 24: integrand and exact antiderivative.
f = lambda t: 1/((t-0.3)**2+0.01)+1/((t-0.9)**2+0.04)+14
intf = lambda t: 14*t+10*np.arctan(10*t-3)+5*np.arctan(5*t-9/2)

# L09, p. 27, lines 27-37: interval, reference curve, exact integral.
a = 0
b = 1
N0 = 100
t0 = np.linspace(a, b, N0+1, endpoint=True)
y0 = f(t0)
I = intf(b)-intf(a)
print(f'True integral = {I:.6f}')

# L09, p. 27, lines 40-48, repeated for the four cases in p. 28.
# Plot commands and loop added to reproduce the p. 28 figure.
fig, axs = plt.subplots(2, 2, figsize=(12, 8), layout='constrained')
for ax, N1 in zip(axs.flat, [4, 8, 16, 32]):
    t1 = np.linspace(a, b, N1+1, endpoint=True)
    y1 = f(t1)
    trap_x1, trap_y1 = drawtrap(t1, y1)
    Ihat1 = integrate.trapezoid(y1, t1)
    err1 = (Ihat1-I)/I*100
    print(f'N = {N1}: integral = {Ihat1:.6f}, error = {err1:.4f}%')
    ax.plot(t0, y0, 'b-', lw=2, label='True y(t)')
    ax.plot(t1, y1, 'ro--', lw=2, label='Approximate y(t)')
    ax.plot(trap_x1, trap_y1, 'k-', label='Trapezoid')
    ax.fill_between(t1, y1, color='lightblue', alpha=0.6,
                    label='Area of Integration')
    ax.text(0.44, 0.43, f'N = {N1}\nTrue Integral = {I:.3f} [m]\n'
            f'Approximate Integral = {Ihat1:.3f} [m]\nError = {err1:.2f} %',
            transform=ax.transAxes, fontsize=8)
    ax.set_title(f'Trapezoidal Rule Integral (N = {N1})')
    ax.set_xlabel('Time (t) [sec]')
    ax.set_ylabel('Velocity v(t) [m/sec]')
    ax.grid()
    ax.legend(fontsize=8)
fig.suptitle('ENGR103 ICA9_3')
fig.savefig('ICA9_3.png', dpi=160)
plt.close(fig)
