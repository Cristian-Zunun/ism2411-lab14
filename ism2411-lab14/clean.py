# Exercise 1
import pandas as pd

df = pd.read_csv('data/messy_sales.csv')

print(df.info())
print(df.isnull().sum())
# Data quality issues:
# 1. Customer ID has 7.54% missing values, region has 2.31%, and quantity sold has 1.96% 
# 2. Unit price is dtype object when it should be float because it has '$' and ',' in the values.
# 3. Order date is dtype object when it should be datetime64.

# Exercise 2
df.columns = df.columns.str.lower().str.replace(' ', '_')
print(df.columns.tolist())