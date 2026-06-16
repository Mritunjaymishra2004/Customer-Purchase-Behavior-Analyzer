# src/analysis.py

import pandas as pd

df = pd.read_csv("../data/processed/cleaned_data.csv")

print("Total Sales:", df['TotalAmount'].sum())

print("Average Order Value:",
      df['TotalAmount'].mean())

top_products = (
    df.groupby('Description')
      ['TotalAmount']
      .sum()
      .sort_values(ascending=False)
)

print(top_products.head(10))