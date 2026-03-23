import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import matplotlib.pyplot as plt

df = pd.read_excel('c:/Users/HP/Desktop/customer/customer_segmentation_dataset.xlsx')

# Feature selection for clustering
features = ['Recency_Days', 'Purchase_Frequency', 'Total_Spend']
X = df[features]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

inertias = []
sil_scores = []
K_range = range(2, 10)

for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(X_scaled)
    inertias.append(kmeans.inertia_)
    score = silhouette_score(X_scaled, kmeans.labels_)
    sil_scores.append(score)

print("K | Silhouette Score | Inertia")
for k, sil, inv in zip(K_range, sil_scores, inertias):
    print(f"{k} | {sil:.4f}  | {inv:.2f}")

