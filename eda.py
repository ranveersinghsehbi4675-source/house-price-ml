import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("house_prices.csv")

# Price distribution
df['price'].hist()
plt.title("Price Distribution")
plt.show()

# Boxplot (improvement)
df['price'].plot(kind='box')
plt.show()