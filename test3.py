import pandas as pd
df = pd.read_csv('data.csv')
for i in df['y']:
    freq=i
    print(freq)