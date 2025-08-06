import pandas as pd
from sklearn.preprocessing import LabelEncoder
# Load the data
data = pd.read_csv("Supermart Grocery Sales - Retail Analytics Dataset.csv")
# Convert 'Order Date' to datetime
data['Order Date'] = pd.to_datetime(data['Order Date'], errors='coerce')
# Drop rows where 'Order Date' is missing
data = data.dropna(subset=['Order Date'])
# Create 'Month' column from 'Order Date'
data['Month'] = data['Order Date'].dt.month_name()
# List of categorical columns to encode
categorical_columns = ['Category', 'Sub Category', 'City', 'Region', 'State', 'Month']
# Dictionary to store encoders (optional, useful if you want to reverse-transform later)
label_encoders = {}
# Loop to encode each column
for col in categorical_columns:
 if col in data.columns:
  le = LabelEncoder()
 data[col] = le.fit_transform(data[col])
 label_encoders[col] = le
else:
 print(f"Column '{col}' not found in the dataset.")
# Show result
print("\nEncoded Data (first 5 rows):")
print(data[categorical_columns].head())