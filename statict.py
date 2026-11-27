import numpy as np 
import pandas as pd
data=pd.read_csv("E:/AI-ML--DIPLOMA/Datasets_dip/Statistics.csv",header=None) 
print("DataSet\n",data)
array=np.array([data]) 
r1 = np.mean(array) 
print("\n MEAN : ", r1) 
r2 = np.std(array)
print("\n STANDARD DIVIATION : ", r2)
r3 = np.var(array)
print("\n VARIANCE : ", r3)
