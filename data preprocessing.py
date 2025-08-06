import pandas as pd
data = pd.read_csv('Supermart Grocery Sales - Retail Analytics Dataset.csv')
print(data.head())
print("\nMissing values in each column:")
print(data.isnull().sum())
# Drop rows with missing values
data.dropna(inplace=True)
# Drop duplicate rows
data.drop_duplicates(inplace=True)