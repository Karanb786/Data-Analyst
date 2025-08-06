import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import LabelEncoder
import warnings
warnings.simplefilter(action='ignore', category=FutureWarning)
# Load the dataset
data = pd.read_csv("Supermart Grocery Sales - Retail Analytics Dataset.csv")
# Convert 'Order Date' to datetime format
data['Order Date'] = pd.to_datetime(data['Order Date'], errors='coerce')
# Drop rows with missing 'Order Date'
data = data.dropna(subset=['Order Date'])
# Create 'Month' column from 'Order Date'
data['Month'] = data['Order Date'].dt.month_name()
# List of categorical columns to encode
categorical_columns = ['Category', 'Sub Category', 'City', 'Region', 'State', 'Month']
# Apply Label Encoding
label_encoders = {}
for col in categorical_columns:
 if col in data.columns:
  le = LabelEncoder()
 data[col] = le.fit_transform(data[col])
 label_encoders[col] = le
else:
 print(f"Column '{col}' not found in the dataset.")
 # Step 1: Distribution of Sales by Category
 plt.figure(figsize=(10, 6))
 sns.boxplot(x='Category', y='Sales', data=data, palette='Set2')
 plt.title('Sales Distribution by Category')
 plt.xlabel('Category')
 plt.ylabel('Sales')
 plt.tight_layout()
 plt.show()
 # Step 2: Sales Trends Over Time
 plt.figure(figsize=(12, 6))
 data.groupby('Order Date')['Sales'].sum().plot(marker='o')
 plt.title('Total Sales Over Time')
 plt.xlabel('Date')
 plt.ylabel('Total Sales')
 plt.tight_layout()
 plt.show()
 # Step 3: Correlation Heatmap
 plt.figure(figsize=(12, 6))
 corr_matrix = data.corr(numeric_only=True)
 sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)
 plt.title('Correlation Heatmap')
 plt.tight_layout()
 plt.show()