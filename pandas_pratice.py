import pandas as pd

a=pd.Series([3,4,5],index=['a','b','c'])

print(a)

b={
    "name":['siva','arun',None,'max','hari'],
    'course':['html',None,'js','react','nodejs'],
    'fees':[100,300,90,77,72]
}

data=pd.DataFrame(b)
print(data)

print(data[['course']])
print(data[data['fees']>=100])

print(data.isnull())
print(data.isnull().sum())
print(data.fillna('unknown'))

data.dropna(inplace=False)
print(data)