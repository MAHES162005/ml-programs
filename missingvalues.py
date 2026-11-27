import pandas as pd 
import numpy as np
data=pd.read_csv("E:/AI-ML--DIPLOMA/Datasets_dip/MissingValue.csv") 
print("DataSet\n ",data)
for d in data: 
    mean_value=data[d].mean()
    print('\nMean Value of Column :',mean_value) 
    data[d]=data[d].fillna(value=mean_value,inplace=True) 
print('\nUPDATED DATAFREAME :')
print(data)
