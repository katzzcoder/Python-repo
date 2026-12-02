import pandas as pd

data = {
    'order_id': [101, 102, 103, 104, 105],
    'region': ['South', 'North', 'East', 'South', 'West'],
    'sales': [500, 800, 300, 1200, 700],
    'profit': [25, -10, 0, 80, 45]
}

df = pd.DataFrame(data)
print(df)

print(type(df['sales']))
print(type(df[['sales']]))
series_region = df['region']

df_orders = df[['order_id', 'sales']]
print(type(series_region))
print(type(df_orders))
print(series_region)
print(df_orders)