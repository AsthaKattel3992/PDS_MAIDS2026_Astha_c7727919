import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

import pickle
import os

# Create the images folder if it does not exist
os.makedirs("images", exist_ok=True)

money_columns = ["amount", "oldbalanceOrg", "newbalanceOrig",
                 "oldbalanceDest", "newbalanceDest"]
transaction_types = ["CASH_IN", "CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER"]
class_names = ["Normal", "Fraud"]


# --LOAD DATA----
def load_data(path):
    data = pd.read_csv(path)
    print(f"Loaded {len(data):,} rows and {data.shape[1]} columns.")
    return data


# --RUN THE PROGRAM----
if __name__ == "__main__":
    data = load_data("Data/Financial_Transactions.csv")
    print(data.head())   # shows the first 5 rows


print("\nMissing values:\n", data.isna().sum())
print("\nFraud count:\n", data['isFraud'].value_counts())

# Cleaning DAta
cleaned_data = data.drop_duplicates()
cleaned_data = data.dropna()
for column in money_columns:
      cleaned_data = cleaned_data[cleaned_data[column] >= 0]  # balances can not be negative
cleaned_data = cleaned_data.drop(["nameOrig", "nameDest"], axis=1)  # IDs are not useful
print("Shape after cleaning:", cleaned_data.shape)

# EDA and measure of Central Tendency
print("\nMean, median and skew:")
print(cleaned_data[money_columns].agg(["mean", "median", "skew"]).T.round(2))
print("\nFraud rate by type (%):")
print((cleaned_data.groupby("type")["isFraud"].mean() * 100).round(2))


# Fraud vs not fraud
plt.figure()
sns.countplot(x='isFraud', data=cleaned_data)
plt.title('Fraud (1) vs Not Fraud (0)')
plt.savefig('images/1_fraud_count.png')
plt.show()

# fraud by transaction type
plt.figure()
sns.countplot(x='type', hue='isFraud', data=cleaned_data)
plt.title('Transactions by Type')
plt.savefig('images/2_fraud_by_type.png')
plt.show()

# correlation between the number columns
# plt.figure(figsize=(8, 6))

correlation_matrix = cleaned_data.corr(numeric_only=True)
sns.heatmap(correlation_matrix, annot=True, fmt=".2f", cmap="coolwarm")
            
# sns.heatmap(cleaned_data[number_columns].corr(), annot=True, fmt='.2f', cmap='coolwarm')

plt.title('Correlation Heatmap')
plt.tight_layout()
plt.savefig('images/3_correlation.png')
plt.show()


# Prepare the Feature
features = cleaned_data[["step"] + money_columns].copy()
for column in money_columns:
    # Log transform because the values are very skewed
    features[column] = np.log1p(features[column])
for transaction_type in transaction_types:
    features["type_" + transaction_type] = (
        cleaned_data["type"] == transaction_type).astype(int)
target = cleaned_data["isFraud"]

# Train the model
features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.33, random_state=7)
fraud_model = LogisticRegression(solver="lbfgs", max_iter=2000)
fraud_model.fit(features_train, target_train)

# Evaluate the model
predicted_labels = fraud_model.predict(features_test)
accuracy = accuracy_score(target_test, predicted_labels)
print("\nAccuracy:", round(accuracy, 4))
print(classification_report(target_test, predicted_labels,
                            target_names=class_names))

confusion_counts = confusion_matrix(target_test, predicted_labels)
sns.heatmap(confusion_counts, annot=True, fmt="d", cmap="Blues",
            xticklabels=class_names, yticklabels=class_names)
plt.title("Confusion matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.savefig("images/confusion_matrix.png")
plt.close()

# Save the model with pickle and check it loads
with open("fraud_model.sav", "wb") as model_file:
    pickle.dump(fraud_model, model_file)
with open("fraud_model.sav", "rb") as model_file:
    loaded_fraud_model = pickle.load(model_file)
loaded_accuracy = loaded_fraud_model.score(features_test, target_test)
print("Loaded model accuracy:", round(loaded_accuracy, 4))

# Use the loaded model on one transaction from the test data
sample_transaction = features_test.iloc[[0]]
if loaded_fraud_model.predict(sample_transaction)[0] == 1:
    print("Sample transaction: Fraud")
else:
    print("Sample transaction: Not fraud")
print("Actual label:", class_names[target_test.iloc[0]])
