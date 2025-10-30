"""import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Random data (5x5 matrix)
data = np.random.rand(5, 5)

# Simple heatmap
sns.heatmap(data, annot=True, cmap="YlGnBu")

plt.title("Simple Heatmap Example")
plt.show()


import seaborn as sns
import matplotlib.pyplot as plt

# Load built-in dataset
df = sns.load_dataset("iris")

# Create pairplot
sns.pairplot(df)

plt.show()

import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = sns.load_dataset("tips")

# Simple boxplot
sns.boxplot(x="day", y="total_bill", data=df)

plt.title("Boxplot of Total Bill by Day")
plt.show()
"""

"""import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data=np.random.rand(5,9)

sns.heatmap(data,annot=True,cmap="coolwarm")
plt.show()
"""
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

i=sns.load_dataset("iris")
print(i)

# sns.pairplot(i)
sns.boxplot(x=i["species"])
plt.show()