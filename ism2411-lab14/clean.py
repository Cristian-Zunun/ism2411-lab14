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

# Exercise 3
print(df.shape)

# Only a small % is missing and we want to keep the rest of the row, so we fill missing quantity_sold with mean
df['quantity_sold'] = df['quantity_sold'].fillna(df['quantity_sold'].mean())

# We drop rows missing order_id or order_date because we can't track/date an order without them
df = df.dropna(subset=['order_id', 'order_date'])

print(df.shape)
print(df.isnull().sum())

# Exercise 4
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
print(df['order_date'].isna().sum())

df['unit_price'] = df['unit_price'].str.replace('$', '', regex=False).str.replace(',', '', regex=False).astype(float)
df['quantity_sold'] = df['quantity_sold'].astype(int)
df['revenue'] = (df['unit_price'] * df['quantity_sold']).round(2)

print(df.dtypes)

# Exercise 5
print(df.duplicated().sum())
df = df.drop_duplicates()
print(df.shape)


# Exercise 6
print(df.describe())

# Suspicious stats:
# 1. quantity_sold has a max of 9,999 even though the median is 3, which pulls the mean up to 11.56.
# Business explanation: 9,999 is a placeholder someone typed in by mistake.
# 2. revenue has a negative min (-$3,268.00) and unit_price has a negative min (-$1,774.99).
# Business explanation: These are customer returns/refunds.

# Drop rows where quantity_sold is 9999 because they are placeholder errors that skew the averages
df = df[df['quantity_sold'] != 9999]
print(df.shape)

# Exercise 7
df.to_csv('data/clean_sales.csv', index=False)

df_check = pd.read_csv('data/clean_sales.csv')
print(df_check.info())

df_clean = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])
print(df_clean.info())