import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv('data.csv')

print(df.to_string()) 
plt.plot(df['x'], df['y'])
plt.xlabel('x')
plt.ylabel('y')
plt.title('Bar Plot of x vs y')
plt.show()