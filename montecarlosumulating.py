import numpy as np
import matplotlib.pyplot as plt

# Set random seed for reproducibility
np.random.seed(9)

nos = int(1e6)  # number of points

# Generate random x and y
x = np.random.rand(nos) * 5       # from 0 to 5
y = np.random.rand(nos) * 10      # from 0 to 10

# Function f(x) = sin(x)^2
f = np.sin(x)**2

# Points below the curve
k_mask = y < f
k = np.where(k_mask, y, np.nan)  # Keep y if inside, else NaN

# Calculate rectangle area
rect_area = (x.max() - x.min()) * (y.max() - y.min())

# Monte Carlo ratio
ratio = np.sum(~np.isnan(k)) / nos
area = ratio * rect_area

print(f"Estimated Area: {area:.6f}")

# Plot
plt.figure(figsize=(7, 6))
plt.scatter(x, y, color='b', s=1, label='All points')
plt.scatter(x[k_mask], y[k_mask], color='r', s=1, label='Points under curve')
plt.grid(True)
plt.xlabel('x', fontsize=20)
plt.ylabel('y', fontsize=20)
plt.title(f"Area calculated = {area:.6f}", fontsize=16)
plt.legend()
plt.show()
