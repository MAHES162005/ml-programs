import numpy as np
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import dendrogram, linkage 
import pandas as pd
data=pd.read_csv("Heirarchy.csv",header=None) 
print("\nDataset\n",data)
linkage_data=linkage(data,method='complete',metric='euclidean') 
linkage_data
dendrogram(linkage_data)
