from sklearn.cluster import KMeans
import pandas as pd
import numpy as np

data =pd.read_csv("kmeans.csv",header=None)
print("dataset:",data)
array=np.array([data])
kmeans=KMeans(n_cluster=2).fit(array.reshape(-1,1))
kmeans.cluster_center_
kmeans.predict(array.reshape(-1,1))
print("cluster poinnts:")
print(array)
print(kmeans.lables_)

for i in range(len(array)):
    print("data:",array[i],"-->cluster points :",kmeans.predict(array[i].reshape(-1,1)),"\n")
    
