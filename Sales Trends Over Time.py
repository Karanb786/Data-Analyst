import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv('Supermart Grocery Sales - Retail Analytics Dataset.csv')
plt.figure(figsize=(12, 6))
data.groupby('Order Date')['Sales'].sum().plot()
plt.title('Total Sales Over Time')
plt.xlabel('Date')
plt.ylabel('Total Sales')
plt.show()