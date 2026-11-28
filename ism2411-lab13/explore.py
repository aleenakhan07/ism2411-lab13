# Exercise 1:

import pandas as pd

df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)


# Exercise 2:

south = df[df['region'] == 'South']

print(len(south))
print(south.head())


# Exercise 3:

top5 = df.sort_values('revenue', ascending=False).head(5)
print(top5)


# Exercise 4:

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print(len(big_south))
print(big_south.head())


# Exercise 5:

df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print(df['per_unit'].mean())


# Exercise 6:

print(df['region'].unique())
print(df['region'].value_counts())


# Exercise 7:

subset = df[['region', 'product', 'revenue']]
print(subset.shape)


# Exercise 8:

df.to_csv('data/explored.csv', index=False)


# Reflection:
#1 A boolean filter keeps only the rows that pass a yes/no test. For example, it keeps only the South rows.
#2 df["revenue"] gives one column as a list, and df[["revenue"]] gives a small table. It matters when you need a table, like when picking several columns.
#3 Pandas handles huge data that would crash Excel. It also saves your steps as code so you can rerun them anytime.
