a={
    "name":"Sivanantham",
    "age":26,
    "email":"siva@mail.com"
}

print(a)
print(a["name"])
a["name"]="Sivanantham MCA"
print(a)

print(a.values())
print(a.get("name"))
print(a.keys())
a.pop("age")
print(a)
print(a.items())
