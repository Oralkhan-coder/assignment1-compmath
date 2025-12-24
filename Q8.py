import math
import matplotlib.pyplot as plt

def f(x):
    return x * math.exp(x) - 2

def bisection(a, b, tol=1e-6):
    n = 0
    c_old = a
    while True:
        c = (a + b) / 2
        if abs(c - c_old) < tol:
            break
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
        c_old = c
        n += 1
    return c, n, abs(c - c_old)

def newton(x, tol=1e-6):
    n = 0
    while True:
        x_new = x - f(x) / (math.exp(x) * (x + 1))
        if abs(x_new - x) < tol:
            break
        x = x_new
        n += 1
    return x_new, n, abs(x_new - x)

def secant(x0, x1, tol=1e-6):
    n = 0
    while True:
        x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
        if abs(x2 - x1) < tol:
            break
        x0, x1 = x1, x2
        n += 1
    return x2, n, abs(x2 - x1)

b = bisection(0, 1)
n = newton(1)
s = secant(0, 1)

x_vals = [i/100 for i in range(0, 200)]
y_vals = [f(x) for x in x_vals]

plt.plot(x_vals, y_vals, label="y = x e^x - 2")
plt.axhline(0)
plt.scatter(b[0], f(b[0]), label="Root", color='red')
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid(True)
plt.show()
