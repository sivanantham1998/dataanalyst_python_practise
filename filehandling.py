import json

f=open("demo.txt","r+")
print(f)
f.write("Hello welcome to Python\n")
f.write("Iam sivanantham")
f.close()
f=open("demo.txt")
print(f.read())
print(f.read())

# a=open("hi.csv","x")
# a.close()
a=open("hi.csv","w")

a.write("name,age,gender")
a.close()

a=open("hi.csv","r")
print(a.read())
a.close()

# with open("sivanantham.xlsx","x") as c:
#   c.write("name,age,gender,mark1")

with open("hi.csv","a") as a:
    a.write("\nsivanantham,26,male")

with open("hi.csv","r") as a:
    print(a.read())

with open("Demo.json") as f:
    content=json.load(f)
    print(content)
    print(content['name'])