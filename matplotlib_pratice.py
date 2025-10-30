import matplotlib.pyplot as plt
import numpy as np
x: list[int]=[2,-2,1,4,6]
y=[1,2,3,4,5]

"""plt.plot(y,x,color="r",marker="o")
plt.title("Demo")
plt.xlabel("x axis")
plt.ylabel("y axis")

plt.legend()
plt.show()"""
"""
plt.bar(y,x,color="red")

plt.show()"""

"""data=np.random.randn(1000)

plt.hist(data,bins=20,color="skyblue",edgecolor="red",data_label="data")

plt.show()"""

x=np.random.randn(50)
y=np.random.randn(50)
plt.scatter(x,y,color="skyblue",edgecolor="black")
plt.pie([30,40,30], labels=["A","B","C"], autopct='%1.1f%%')
plt.show()