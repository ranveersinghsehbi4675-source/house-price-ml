import pandas as pd

# Load dataset
df = pd.read_csv("house_prices.csv")

# Show first 5 rows
print(df.head())

# Show structure
print(df.info())

# Show summary
print(df.describe())