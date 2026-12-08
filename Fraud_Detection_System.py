import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import gradio as gr
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# --LOAD DATA----
def load_data(path):
    """Read the CSV file into a pandas DataFrame."""
    data = pd.read_csv(path)
    print(f"Loaded {len(data):,} rows and {data.shape[1]} columns.")
    return data


# --RUN THE PROGRAM----
if __name__ == "__main__":
    data = load_data("Data/Financial_Transactions.csv")
    print(data.head())   # shows the first 5 rows


# ------Exploratory Analysis-----
# df.shape              # rows and columns
# df.info()             # column types
# df.describe()         # mean, min, max, etc.
# df.isna().sum()       # missing values per column
# df["isFraud"].value_counts()   # how many fraud vs not fraud


# ---------- 2. EXPLORE DATA (EDA) ----------
print("\nMissing values:\n", data.isna().sum())
print("\nFraud count:\n", data['isFraud'].value_counts())
print("\nFraud rate by type:\n", data.groupby('type')['isFraud'].mean())
print("\nMedian amount (0 = not fraud, 1 = fraud):\n",
      data.groupby('isFraud')['amount'].median())
print("\nMedian sender balance before:\n",
      data.groupby('isFraud')['oldbalanceOrg'].median())
print("\nShare of senders left with 0 balance:\n",
      (data['newbalanceOrig'] == 0).groupby(data['isFraud']).mean())



# Chart 1: fraud vs not fraud
plt.figure()
sns.countplot(x='isFraud', data=data)
plt.title('Fraud (1) vs Not Fraud (0)')
plt.savefig('images/1_fraud_count.png')
plt.show()

# Chart 2: fraud by transaction type
plt.figure()
sns.countplot(x='type', hue='isFraud', data=data)
plt.title('Transactions by Type')
plt.savefig('images/2_fraud_by_type.png')
plt.show()

# Chart 3: correlation between the number columns
plt.figure(figsize=(8, 6))
number_columns = ['step', 'amount', 'oldbalanceOrg', 'newbalanceOrig',
                  'oldbalanceDest', 'newbalanceDest', 'isFraud']
sns.heatmap(data[number_columns].corr(), annot=True, fmt='.2f', cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.savefig('images/3_correlation.png')
plt.show()
