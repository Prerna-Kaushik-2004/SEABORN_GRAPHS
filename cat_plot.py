import matplotlib.pyplot as plt 
import seaborn as sns 
var=sns.load_dataset("penguins").head(10)
sns.set_context("poster",font_scale=0.5)
sns.catplot(x="flipper_length_mm",y="bill_length_mm",data=var,hue="sex",palette="Oranges",kind="point")
sns.despine()
plt.tight_layout()
plt.show()