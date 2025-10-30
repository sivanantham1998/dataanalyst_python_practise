import pandas as pd

li={
"course":["html","css","javascript","html","css"],
"fees":[3000,4000,20000,4000,3000]
}
order=['a','b',"c","e","f"]
# a=pd.Series(li,index=order)
a=pd.DataFrame(li,index=order)
print(a)

print(a[['course']])
print(a[a['fees']>5000])

b={
    'name':['Karthik',"Sivanantham","Arunkumar"],
    "fees":[3000,None,None]
}

df=pd.DataFrame(b)
print(df.isnull())
print(df.isnull().sum())

# c=df.fillna('unknown')
# print(c)
d=df.dropna(inplace=False,axis=1)
print(d,"demo")


department={
    'department': ['IT', 'IT', 'HR', 'HR', 'Finance', 'Finance'],
    'employee': ['A', 'B', 'C', 'D', 'E', 'F'],
    'salary': [50000, 60000, 45000, 47000, 52000, 53000]
}

data=pd.DataFrame(department)
print(data)
x=data.groupby('department')['salary'].sum()
print(x)

df1 = pd.DataFrame({
    'id': [1, 2],
    'name': ['Alice', 'Bob']
})

df2 = pd.DataFrame({
    'id': [1, 4],
    'name': ['Charlie', 'David']
})

concatOption=pd.concat([df1,df2])
print(concatOption)

merging=pd.merge(df1,df2,on="id",how='right')
print(merging)

print(df1,"\n",df2)

demo1=pd.DataFrame({
    "name":["Siva","Arun"]
})

demo2=pd.DataFrame({
    "mark":[200,240]
})

joined=demo1.join(demo2)
print(joined)

df1=pd.DataFrame({
    'id':[1,None]
})

df2=pd.DataFrame({
    'id':[None,2]
})

combined=df1.combine_first(df2)
print(combined)