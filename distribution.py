import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import norm

# Generate normally distributed data
data = np.random.normal(loc=100, scale=15, size=1000)  # mean=100, std=15

# Calculate mean & std
mean = np.mean(data)
std = np.std(data)

# Pick a value to calculate Z-score
x_value = 130
z_score = (x_value - mean) / std
print(f"Value: {x_value}, Z-Score: {z_score:.2f}")

# Plot normal distribution
plt.figure(figsize=(10,5))
sns.histplot(data, bins=30, kde=True, color="skyblue", stat="density")

# Add mean line
plt.axvline(mean, color='red', linestyle='--', label=f"Mean = {mean:.2f}")

# Add x_value line
plt.axvline(x_value, color='green', linestyle='--', label=f"X = {x_value} (Z={z_score:.2f})")

plt.legend()
plt.title("Normal Distribution with Z-Score")
plt.show()
