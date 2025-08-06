import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
# Load dataset
data = pd.read_csv('Supermart Grocery Sales - Retail Analytics Dataset.csv')
# Convert 'Order Date' to datetime
data['Order Date'] = pd.to_datetime(data['Order Date'], errors='coerce')
# Drop rows with invalid/missing dates
data = data.dropna(subset=['Order Date'])
# Create 'Month' column from 'Order Date'
data['Month'] = data['Order Date'].dt.month_name()
# ----------------------------------------
# Label encode all relevant categorical columns
label_cols = ['Category', 'Sub Category', 'City', 'Region', 'State', 'Month']
le = LabelEncoder()
for col in label_cols:
 if col in data.columns:
  data[col] = le.fit_transform(data[col])

#Select features and target
features = data.drop(columns=['Order ID', 'Customer Name', 'Order Date', 'Sales']) # Now safe to keep 'Month'
target = data['Sales']
# Split the data
X_train, X_test, y_train, y_test = train_test_split(
 features, target, test_size=0.2, random_state=42
)
# Feature scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)
print(X_train[:5]) # Scaled values
print(features.dtypes)
