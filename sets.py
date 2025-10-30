"""
a={"hello","css","javascript","react","js"}
print(a)
print(len(a))
a.add("hello_erode")
a.remove("hello")
a.update({"sfjsdafidsaufb"})
b=a.union({"ereycb"})
print(b)
print(a)
x={2,3,4}
y={4,5,3}

x.intersection_update(y)
print(x)

z=x.intersection(y)
print(z)



c={"html"}

print(c)

"""

a={"html","css","javascript","react"}
b={"hello"}
print(len(a))
a.add("node js")
a.remove("css")
a.update(b)
c=a.union({"w3schools"})
print(a)
print(c)

x={1,2,3}
y={3,4,1}

x.intersection_update(y)
print(x)
z=x.intersection(y)
print(z)

p={1,2,3,4}
q={4,5,6,7}
result=p.symmetric_difference(q)
print(result)