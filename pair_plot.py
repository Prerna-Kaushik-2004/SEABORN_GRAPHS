import matplotlib.pyplot as plt
import seaborn as sns 
var=sns.load_dataset("penguins")
print(var)
#sns.pairplot(var)
#sns.pairplot(var,hue="sex")
#sns.pairplot(var,vars=["bill_length_mm","bill_depth_mm","flipper_length_mm"],hue="sex",hue_order=(["Female","Male"]))
#sns.pairplot(var,x_vars=["bill_length_mm","bill_depth_mm"],hue="sex",hue_order=(["Female","Male"]))
sns.pairplot(var,hue="sex",kind="reg")#kind="scatter","kde","hist","reg"
plt.show()