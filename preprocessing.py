import pandas as pd

df = pd.read_csv("house_prices.csv")

# Drop unnecessary columns
df = df.drop(['date', 'street', 'country'], axis=1)

# Handle missing values
df.fillna(method='ffill', inplace=True)

# Encoding
df = pd.get_dummies(df, drop_first=True)

print(df.head())