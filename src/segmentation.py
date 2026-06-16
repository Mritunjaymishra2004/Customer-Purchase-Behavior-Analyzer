# src/segmentation.py

import pandas as pd
from sklearn.cluster import KMeans

df = pd.read_csv("../data/processed/cleaned_data.csv")

customer_data = (
    df.groupby('CustomerID')
      ['TotalAmount']
      .sum()
      .reset_index()
)

kmeans = KMeans(
    n_clusters=4,
    random_state=42
)

customer_data['Cluster'] = kmeans.fit_predict(
    customer_data[['TotalAmount']]
)

print(customer_data.head())