import math
import matplotlib.pyplot as plt

true_var = math.exp(1)
errors = []
Ns = [2, 4, 6, 8, 10]

for N in Ns:
    approx = sum(1/math.factorial(n) for n in range(N+1))
    rel_error = abs(true_var - approx) / true_var
    errors.append(rel_error)

plt.semilogy(Ns, errors, marker='o', color='r')
plt.xlabel("Number of Terms (N)")
plt.ylabel("Relative Error")
plt.grid()
plt.show()
