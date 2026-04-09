import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("house_prices.csv")

# Correct target column
df['price'].hist()
plt.title("Price Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.show()

corr = df.corr(numeric_only=True)
print(corr['price'].sort_values(ascending=False))