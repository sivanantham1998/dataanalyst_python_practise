# number=int(input('ENTER NUMBER  HERE:'))
# f1,f2=0,1
# f3=f1+f2
# print(f1)
# print(f2)
# for i in range(1,number+1):
#     print(f3)
#     f1=f2
#     f2=f3
#     f3=f1+f2


number = int (input('ENTER NUMBER HERE:'))
f1,f2=0,1

if number >=1 :
    print(f1)
if number >=2:
    print(f2)

for i in range(2,number):
    f3=f1+f2
    print(f3)
    f1=f2
    f2=f3

