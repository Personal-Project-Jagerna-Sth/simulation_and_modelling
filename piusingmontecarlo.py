import numpy as np
import matplotlib.pyplot as plt

# Set seed
np.random.seed(9)
nos = int(1e3)

# Random points in [0,10]
x = np.random.rand(nos) * 10
y = np.random.rand(nos) * 10

r = 5
inside_circle = np.sqrt((x - 5)**2 + (y - 5)**2) <= r

# Keep y for points inside, else NaN
k = np.where(inside_circle, y, np.nan)

# Monte Carlo estimation of Pi
ratio = np.sum(~np.isnan(k)) / nos
Pi_value = ratio * 4

print(f"Estimated Pi value: {Pi_value:.6f}")

# Plot
plt.figure(figsize=(6, 6))
plt.scatter(x, y, color='b', s=10, label='All points')
plt.scatter(x[inside_circle], y[inside_circle], color='r', s=10, label='Inside circle')
plt.grid(True)
plt.xlabel('x', fontsize=20)
plt.ylabel('y', fontsize=20)
plt.title(f"Pi value estimated = {Pi_value:.6f}", fontsize=18)
plt.legend()
plt.show()
