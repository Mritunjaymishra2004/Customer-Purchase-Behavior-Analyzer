# src/data_cleaning.py

import pandas as pd

df = pd.read_excel("../data/raw/online_retail.xlsx")

print(df.shape)

df.drop_duplicates(inplace=True)

df.dropna(inplace=True)

df['TotalAmount'] = df['Quantity'] * df['UnitPrice']

df.to_csv("../data/processed/cleaned_data.csv", index=False)

print("Cleaning Complete")