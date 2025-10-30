import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data=np.random.normal(loc=50,size=100,scale=100)

plt.figure(figsize=(12,6))
plt.subplot(1,3,2)
plt.hist(data,bins=30,color="blue",edgecolor="red")
sns.boxplot(y=data, color="lightgreen")
plt.title("Boxplot")
sns.barplot(data)
plt.show()