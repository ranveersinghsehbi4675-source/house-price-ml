import pandas as pd

# Load dataset
df = pd.read_csv("house_prices.csv")

# Check missing values
print(df.isnull().sum())

# Fill missing numerical values with mean
df.fillna(df.mean(numeric_only=True), inplace=True)

# Convert categorical columns into numbers
df = pd.get_dummies(df, drop_first=True)

print(df.head())
