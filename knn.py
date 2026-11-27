import numpy as np 
import pandas as pd
dataset=pd.read_csv("E:/AI-ML--DIPLOMA/Datasets_dip/KNN.csv") 
X = dataset.iloc[:, :-1].values
Y = dataset.iloc[:, -1].values 
print(dataset)
print(len(X))
from sklearn.model_selection import train_test_split
# Adjusting test_size to 0.2 (2 samples) or explicitly listing labels ensures stability 
X_train,X_test,Y_train,Y_test=train_test_split(X,Y,test_size=0.2,random_state=0)
print(len(X_train)) 
print(len(Y_test))
from sklearn.neighbors import KNeighborsClassifier
classifier = KNeighborsClassifier(n_neighbors = 3, metric = 'minkowski', p = 2)
classifier.fit(X_train, Y_train) 
Y_pred = classifier.predict(X_test)
from sklearn.metrics import confusion_matrix, accuracy_score 
cm = confusion_matrix(Y_test, Y_pred, labels=[0, 1]) 
print(cm)
accuracy_score(Y_test, Y_pred)
