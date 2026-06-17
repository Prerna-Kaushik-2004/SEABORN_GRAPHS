import matplotlib.pyplot as plt
import seaborn as sns 
var=sns.load_dataset("penguins")
gph=sns.FacetGrid(var,col="sex",hue="island",palette="summer")
#gph.map(plt.scatter,"species","bill_length_mm").add_legend()
gph.map(plt.bar,"species","bill_length_mm").add_legend()
plt.show()