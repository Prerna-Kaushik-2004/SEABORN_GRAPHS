import matplotlib.pyplot as plt
import seaborn as sns 
var=sns.load_dataset("penguins")
sns.stripplot(x="species",y="flipper_length_mm",data=var,hue="sex",marker="^",linewidth=0.1,edgecolor="g",jitter=0.1,)
plt.show()