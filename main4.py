import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv('data.csv')

print(df.to_string()) 
plt.hist(df['y'], bins=20)
plt.xlabel('y')
plt.ylabel('Frequency')
plt.title('Histogram of y')
plt.show()
