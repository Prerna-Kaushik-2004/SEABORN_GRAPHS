import matplotlib.pyplot as plt
import seaborn as sns 
var=sns.load_dataset("penguins")
print(var)
sns.countplot(x="sex",data=var,hue="island",color="g",saturation=0.5)
plt.show()