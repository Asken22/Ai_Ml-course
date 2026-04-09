import pandas as pd

series=pd.Series([1,2,3,4,5])
print(series)

#definig index

series2=pd.Series([1,2,3,4,5], index=['a','b','c','d','e'])
print(series2)

series3=pd.Series([1,2,"Twenty"])
print(series3)