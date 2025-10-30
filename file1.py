# f=open("country.txt","x")
# print(f)

# with (open("country.txt","r+")) as a:
#     a.write("hello welcome to python \n thanks")
#
#
# c=open('country.txt',"a")
# c.write("happy to see you")
# c.close()
# b=open('country.txt',"r")
# print(b.read())
# b.close()

# a=open('a.json',"x")
import json
b=open('a.json',"r")
content=json.load(b)
print(content)
b.close()

c=open("a.json","a")
c.write('{"gender":"male"}')
