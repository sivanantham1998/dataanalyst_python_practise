user = "sIvananTham"
print(len(user))
print(user.upper())
print(user.lower())
print(user.strip())
print(user.replace("a","ss"))
print(user.split(" "))
print(user.find("s"))
print(user.startswith("s"))
print(user.endswith("m"))
print(f"My name is {user}")
if user.__contains__('s'):
    print('True it ')
else:
    print('False')

print(user.swapcase())