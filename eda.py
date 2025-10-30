import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df=sns.load_dataset("titanic")
print(df.head())

print(df.isnull().sum())

sns.countplot(x="alive",data=df)
plt.show()

sns.barplot(data=df,x="sex",y="alive")
plt.show()

sns.heatmap(df.corr(),annot=True)
plt.show()