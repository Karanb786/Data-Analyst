import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
data = pd.read_csv('Supermart Grocery Sales - Retail Analytics Dataset.csv')
# Convert 'Order Date' to datetime and drop invalid ones
data['Order Date'] = pd.to_datetime(data['Order Date'], errors='coerce')
data.dropna(subset=['Order Date'], inplace=True)
# Create 'Month' column
data['Month'] = data['Order Date'].dt.month_name()
# Label encode categorical columns
label_cols = ['Category', 'Sub Category', 'City', 'Region', 'State', 'Month']
le = LabelEncoder()
for col in label_cols:
 if col in data.columns:
  data[col] = le.fit_transform(data[col])

features = data.drop(columns=['Order ID', 'Customer Name', 'Order Date', 'Sales'])
target = data['Sales']
# Split into train and test sets
X_train, X_test, y_train, y_test = train_test_split(
 features, target, test_size=0.2, random_state=42
)
# Feature scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)
model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
# Step 7: Evaluate the Model
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print(f"Mean Squared Error: {mse:.2f}")
print(f"R-squared Score: {r2:.2f}")
print("First 5 Predicted Sales:", y_pred[:5])
