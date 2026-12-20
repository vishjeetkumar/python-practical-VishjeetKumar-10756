# Name: vishjeet kumar
# Roll Number: RU-25-10756
# Unit: 5 | Question: 5.1
import pandas as pd
from pathlib import Path

folder = Path(__file__).resolve().parent
rows = [(i+1, f'2026-12-{i+1:02}', ['East','West','North'][i%3],
         ['Electronics','Stationery'][i%2], ['Mouse','Notebook'][i%2],
         i+2, [500,50][i%2]) for i in range(15)]
df = pd.DataFrame(rows, columns=['Order_ID','Date','Region','Category',
                                 'Product','Units_Sold','Unit_Price'])
df.loc[2,'Units_Sold'] = float('nan')
df.loc[4,'Region'] = None
df.loc[6,'Unit_Price'] = float('nan')
df = pd.concat([df, df.iloc[:2]], ignore_index=True)
df.to_csv(folder/'sales_raw.csv', index=False)
df = df.drop_duplicates().copy()
for col in ['Units_Sold','Unit_Price']:
    df[col] = df[col].fillna(df[col].median())
for col in ['Region','Category','Product']:
    df[col] = df[col].fillna(df[col].mode()[0])
df['Total_Sales'] = df['Units_Sold'] * df['Unit_Price']
print('Sales above 1000:\n', df.loc[df.Total_Sales > 1000])
print('First five rows:\n', df.iloc[:5])
for col in ['Region','Category']:
    print(col, '\n', df.groupby(col)['Total_Sales'].agg(['sum','mean','count']))
print(df.describe())
df.to_csv(folder/'sales_cleaned.csv', index=False)
