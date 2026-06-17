import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import numpy as np

#x=sns.load_dataset("penguins").head(10)
#var=x.drop(columns=(["species","island","bill_length_mm","sex"]))
#var.dropna(inplace=True)
#print(var)
#sns.heatmap(var,vmin=3000,vmax=4000,cmap='PuOr',annot=True)
#plt.show()

arr=np.linspace(1,10,10).reshape(2,5)
arr2=np.array([['a0','a1','a2','a3','a4',],
               ['a5','a6','a7','a8','a9',]])
sns.heatmap(arr,annot=arr2,fmt="s")
plt.show()