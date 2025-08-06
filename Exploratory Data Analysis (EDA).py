import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Update the path as per your file location
data = pd.read_csv('Supermart Grocery Sales - Retail Analytics Dataset.csv')
plt.figure(figsize=(10, 6))
sns.boxplot(x='Category', y='Sales', data=data, palette='Set2')
plt.title('Sales Distribution by Category')
plt.xlabel('Category')
plt.ylabel('Sales')
plt.show()