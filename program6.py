import pandas as pd
from sklearn.cluster import KMeans

# Sample dataset
data = {
    'Age': [22, 25, 47, 52, 46, 56, 23, 24],
    'Income': [25000, 27000, 80000, 90000, 85000, 95000, 26000, 28000]
}

df = pd.DataFrame(data)

kmeans = KMeans(n_clusters=2, random_state=42)

df['Cluster'] = kmeans.fit_predict(df[['Age', 'Income']])

print(df)

print("\nCluster Centers:")
print(kmeans.cluster_centers_)