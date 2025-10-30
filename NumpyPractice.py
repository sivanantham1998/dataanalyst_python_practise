import numpy as np

n1=np.array([3,4,5,6,4,6])
print(n1)

n2=np.zeros([1,3],dtype="int")
print(n2)

n3=np.ones([2,3])
print(n3)

n4=np.arange(10)
print(n4)

print(n4.shape)
print(n4.itemsize)


print(np.sort(n1,axis=0))

a=n1.reshape(3,2)

print(a)