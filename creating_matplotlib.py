import matplotlib.pyplot as plt

x=["Siva","Arun","mathew","max","kavi"]
y=[200,278,150,200,80]
# line  chart
'''
plt.plot(x,y,color="red",linestyle="--",marker=".",linewidth="2",markersize=10)
plt.title("demo report")
plt.xlabel("student")
plt.ylabel('score')
plt.grid(True)
plt.xticks(rotation=90)
plt.show()
'''

# bar chart
'''
plt.bar(x,y,label="Test1",color="red")
plt.legend()
plt.xlabel('Name')
plt.ylabel('Score')
for i in range(len(x)):
    plt.text(x[i],y[i],str(y[i]),ha="center",va="bottom")
plt.show()
x = ["Siva", "Arun", "Mathew", "Max", "Kavi"]
y1 = [200, 300, 150, 200, 80]
y2 = [100, 250, 200, 180, 120]
'''

# histogram
scores=[56, 67, 45, 89, 76, 55, 90, 73, 88, 66, 50, 62, 78, 85, 93]
plt.hist(scores,bins=5,color="green",edgecolor="black")
for i in range(len(scores)):
    plt.text(scores,None,str(scores[i]),ha="center",va="bottom")
plt.show()


# line chart
"""
plt.plot(x, y1, label='Test 1', color='blue', marker='o')
plt.plot(x, y2, label='Test 2', color='green', marker='s')

plt.title("Comparison of Scores")
plt.xlabel("Students")
plt.ylabel("Scores")
plt.legend()
plt.grid(True)
plt.show()
"""

# barchart
'''
plt.bar(x,y)
plt.plot(x,y,color="red")
for i in range(len(x)):
    plt.text(x[i],y[i],str(y[i]),ha="center",va="bottom",color="red",fontweight="bold")
plt.show()
'''