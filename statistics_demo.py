import numpy as np
from statistics import mode
marks=[34,67,45,34,56,20]

print(np.mean(marks))
print(np.median(marks))
print(mode(marks))

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

data = [50, 55, 60, 65, 70, 75, 80, 85, 90, 95]

plt.figure(figsize=(6,5))
sns.boxplot(data=data)

# Add mean as a red dot
plt.scatter(0, np.mean(data), color='red', label='Mean', zorder=3)
plt.legend()
plt.title("Boxplot showing Median and Mean")
plt.show()
