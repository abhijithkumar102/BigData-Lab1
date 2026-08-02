import pandas as pd

sales = {
    'Product': ['Laptop', 'Mouse', 'Keyboard', 'Laptop', 'Mouse', 'Monitor'],
    'Quantity': [5, 10, 8, 3, 12, 4],
    'Price': [50000, 500, 1200, 50000, 500, 15000]
}

df = pd.DataFrame(sales)

# Revenue
df['Revenue'] = df['Quantity'] * df['Price']

print("\nSales Data")
print(df)

print("\nTotal Revenue:", df['Revenue'].sum())

print("\nRevenue by Product")
print(df.groupby('Product')['Revenue'].sum())

highest = df.loc[df['Revenue'].idxmax()]
print("\nHighest Revenue Product")
print(highest)