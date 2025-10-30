"""import json

# with open("Siva.json","x") as a:
#     pass

with open("Siva.json","r") as a:
    content=json.load(a)
    print(content["name"])
"""
import json

data={
    "name":"Sivanantham",
    "age":28
}

with open("Siva.json","w") as a:
    z=json.dump(data,a)
    print(z)