import pandas as pd

data = {
    'Fruit': ['Apple', 'Banana', 'Orange', 'Mango', 'Apple'],
    'Price': [20, 50, 80, 50, 40],
    'Stock': [10, 20, 15, 5, 8]
}

df = pd.DataFrame(data)

print("--- Original Data ---")
print(df)
print("\n")

df['Total Value'] = df['Price'] * df['Stock']

print("--- Data with Total Value ---")
print(df)
print("\n")

e_fruits = df[df['Price'] > 40]

print("--- Expensive Fruits (Price > 40) ---")
print(e_fruits[['Fruit', 'Price']])
print("\n")


total = df['Total Value'].sum()

print(f"The total value of the store inventory is: {total}")