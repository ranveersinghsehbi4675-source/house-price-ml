import pandas as pd

df = pd.read_csv("house_prices.csv")

# Create new features

# Total area
df['total_area'] = df['sqft_living'] + df['sqft_basement']

# House age
df['house_age'] = 2024 - df['yr_built']

# Renovation age
df['renovation_age'] = 2024 - df['yr_renovated']

# Fill missing renovation values
df['renovation_age'].replace(2024, 0, inplace=True)

print(df[['total_area', 'house_age', 'renovation_age']].head())