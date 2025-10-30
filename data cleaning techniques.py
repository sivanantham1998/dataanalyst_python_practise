import pandas as pd

df=pd.DataFrame({
    'name':['Siva',"Arun"],
    'course':[None,'Python'],
    'fees':[None,None]
})

# print(df)
# filterd=df.dropna(subset=['name'])
# print(filterd)
# filter1=df.dropna(axis=0)
# print(filter1)

# a=df.fillna("-")
# print(a)
#
# b=df['fees'].fillna("no fees")
# print(b)
#
# data = {
#     'name': ['Siva', 'Siva', 'Arun', 'Meena', 'Arun'],
#     'course': ['Python', 'Python', 'Java', 'Python', 'Java'],
#     'fees': [1000, 1000, 1200, 1000, 1200]
# }
#
# df1 = pd.DataFrame(data)
# print("Original DataFrame:")
# print(df1)
#
# remove_duplicate=df1.drop_duplicates()
# print(remove_duplicate)
#
# upper_case=df1['name'].str.upper()
# print(upper_case)


data = {
    'name': ['Siva', 'Siva', 'Arun', 'Meena', 'Surendhar'],
    'course': ['Python', 'Python', 'Java', 'Python', 'Java'],
    'fees': [1000, 1000, 1200, 1000, 1200]
}

df=pd.DataFrame(data)
print(df)

# str_method=df['name'].str.upper()
# str_method=df['name'].str.lower()
str_method=df['name'].str.replace("S","ss")

print(str_method)

# regex_method=df['name'].str.contains('Siva',regex=True)
regex_method=df['name'].str.match('^S.*')
# regex_method=df['name'].str.extract(r'Name (\D+)')
#
print(regex_method)
print(df.dtypes)
df['fees']=df['fees'].astype(str)
print(df)

