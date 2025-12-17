import pandas as pd
df=pd.DataFrame({
    'A':[1,2,3],
    'B':[4,5,6],
    'C':[7,8,9]
})

#Select column
print(df['B'])
#Select rows by index label
print(df.loc[0])
#select rows by integer position
print(df.iloc[0:1])
#conditionl selection
print(df[df['C']>4])