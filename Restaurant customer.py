import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
tips = sns.load_dataset("tips")

# Set style
sns.set_theme(style="whitegrid", palette="muted")

# 1. Scatter plot with regression line: Total bill vs Tip
plt.figure(figsize=(7,5))
sns.regplot(data=tips, x="total_bill", y="tip", scatter_kws={"alpha":0.6})
plt.title("Relationship Between Total Bill and Tip")
plt.show()

# 2. Boxplot: Tips by Day and Gender
plt.figure(figsize=(7,5))
sns.boxplot(data=tips, x="day", y="tip", hue="sex")
plt.title("Tip Distribution by Day and Gender")
plt.show()

# 3. Violin plot: Total bill by Party Size
plt.figure(figsize=(7,5))
sns.violinplot(data=tips, x="size", y="total_bill", inner="quartile")
plt.title("Total Bill Distribution by Party Size")
plt.show()

# 4. Heatmap: Correlation between numeric variables
plt.figure(figsize=(6,4))
sns.heatmap(tips.corr(numeric_only=True), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.show()

# 5. FacetGrid: Scatter plots by Time and Gender
g = sns.FacetGrid(tips, col="time", row="sex", margin_titles=True, height=3)
g.map_dataframe(sns.scatterplot, x="total_bill", y="tip", hue="day", alpha=0.7)
g.add_legend()
plt.show()
