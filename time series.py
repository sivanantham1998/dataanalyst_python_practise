import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose

# Example dataset
df = pd.read_csv("AirPassengers.csv")   # monthly airline passengers
df['Month'] = pd.to_datetime(df['Month'])
df.set_index('Month', inplace=True)

# 1. Plot raw data
plt.figure(figsize=(10,5))
plt.plot(df['Passengers'])
plt.title("Air Passengers Time Series")
plt.show()

# 2. Decompose
result = seasonal_decompose(df['Passengers'], model='multiplicative')
result.plot()
plt.show()
