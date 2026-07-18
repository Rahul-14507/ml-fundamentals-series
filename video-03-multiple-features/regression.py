import numpy as np
import pandas as pd

df = pd.read_csv('https://raw.githubusercontent.com/Rahul-14507/ml-fundamentals-series/refs/heads/main/video-03-multiple-features/cooldrink_sales.csv')

print(df.head())
print(df.shape)
print(df.describe())