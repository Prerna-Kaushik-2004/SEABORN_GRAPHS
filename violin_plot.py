import matplotlib.pyplot as plt
import seaborn as sns 
var=sns.load_dataset('penguins')
print(var)
#sns.violinplot(x="sex",y="bill_length_mm",data=var,hue="species",split=True,density_norm='count',inner='stick')#inner={'quantile','point','stick',None'}
#sns.violinplot(x=var["bill_length_mm"])#for single violin plot
sns.violinplot(y=var["bill_length_mm"])#for vertical single violin plot
plt.show()