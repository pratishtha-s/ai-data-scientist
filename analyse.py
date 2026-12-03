import pandas as pd

data = pd.read_csv("people.csv")

print("First five rows:")
print(data.head())

print("\nRows and columns:")
print(data.shape)

print("\nColumn types:")
print(data.dtypes)

print("\nMissing values per column:")
print(data.isna().sum())

print("\nNumeric summary:")
print(data.describe())