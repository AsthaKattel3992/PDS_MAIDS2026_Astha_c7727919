import pandas as pd
import os
from pathlib import Path

# Task 1: File Handling the Professional Way
#catch one specific error
try:
    df = pd.read_csv("missing_file.csv")
except FileNotFoundError:
    print("File does not exist.")

#catch any error and show what it was
try:
    df = pd.read_csv("data.csv")
    print("data.csv loaded successfully")
except Exception as e:
    print("Something went wrong:", e)


# TASK2 - Working Directory & File Paths (Real-World Skill)

# Where am I?
print(os.getcwd())

# Build a path to data/data.csv the modern way
file_path = Path("data") / "data.csv"
print(file_path)

# df = pd.read_csv(file_path)
# print(df)


# TASK3 - DATA VALIDATION

df = pd.read_csv("Data/data.csv", index_col=0)

print("Shape (rows, columns):")
print(df.shape)

print("\nInfo:")
df.info()

print("\nMissing values per column:")
print(df.isna().sum())

print("\nData types:")
print(df.dtypes)