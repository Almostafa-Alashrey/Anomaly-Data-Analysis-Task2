#importing libraries
import pandas as pd
import numpy as np

# 1 load Data
df = pd.read_csv("ecommerce_users.csv")

# 2 data overview
df.info()
print(df.describe())

# 3 DATA CLEANING
# 3.1 Fill Missing Age with the average
age_mean = df['age'].mean() 
df['age'].fillna(age_mean, inplace=True) 

# 3.2 Fill Missing Purchases with 0
df['total_purchases'].fillna(0, inplace=True)

# 3.3 Convert float columns to integers to save space
df['age'] = df['age'].astype(int)
df['total_purchases'] = df['total_purchases' ].astype(int)

print("--- Cleaned Data Frame ---")
print(df.head())
#4 Calculations
# 4.1 total revenue from active users only
active_revenue = df[df['account_status'] == 'Active']['revenue'].sum()
print("Total Revenue from Active Users:", active_revenue)

# 4.2 average purchases for each tier
avg_purchase = df.groupby('subscription_tier')['total_purchases'].mean()
print("\n--- Average Purchases per Tier ---")
print(avg_purchase)

# bonus questions:  How much lost revenue from Inactive accounts?
lost_revenue = df[df['account_status'] =='Inactive']['revenue'].sum()
print("Total Lost Revenue from Inactive Users:", lost_revenue)