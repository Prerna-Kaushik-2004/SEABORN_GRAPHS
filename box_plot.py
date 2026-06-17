import matplotlib.pyplot as plt
import seaborn as sns 
var=sns.load_dataset("penguins")
print(var)
sns.set_style="whitegrid"
sns.boxplot(x="species",y="body_mass_g",data=var,hue="sex",showmeans=True,meanprops={"marker":"p","markeredgecolor":"r"})
plt.show()
