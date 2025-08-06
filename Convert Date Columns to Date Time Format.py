import pandas as pd
data = pd.read_csv('Supermart Grocery Sales - Retail Analytics Dataset.csv')
data['Order Date'] = pd.to_datetime(data['Order Date'], errors='coerce')
# Extract day, month, and year from 'Order Date'
data['Order Day'] = data['Order Date'].dt.day
data['Order Month'] = data['Order Date'].dt.month
data['Order Year'] = data['Order Date'].dt.year
data['Order Month Name'] = data['Order Date'].dt.strftime('%B')
data['Order Day Name'] = data['Order Date'].dt.strftime('%A')
data['Order Year'] = data['Order Year'].astype(str)
print(data[['Order Date', 'Order Day', 'Order Month', 'Order Year', 'Order Month Name', 'Order Day Name']].head())