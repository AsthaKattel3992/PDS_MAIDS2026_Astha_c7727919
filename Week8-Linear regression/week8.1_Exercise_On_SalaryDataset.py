import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# cleaning dataset
dataset = pd.read_csv("Data/Salary_Data.csv")

print(dataset.head())

print(dataset.isnull().sum())

# Drop rows with missing values
dataset = dataset.dropna()


print(dataset.shape)

# Plot Experience vs Salary to check the relationship
x1 = dataset.iloc[:, 0].values
y1 = dataset.iloc[:, 1].values
plt.figure()
plt.scatter(x1, y1, label='Experience', color='Green', s=50)
plt.xlabel('Years of Experience')
plt.ylabel('Salary')
plt.title('Experience vs Salary')
plt.legend(loc="lower right")
plt.savefig("experience_vs_salary.png", bbox_inches="tight")
plt.show()

# Correlation between the two variables
print(dataset.corr(numeric_only=True))

# Separate the independent and dependent variables
# X - independent variable (experience)
X = dataset.iloc[:, 0:1].values
print(X)

# y - dependent / target variable (salary)
y = dataset.iloc[:, 1].values
print(y)

# Split the dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=123)

# Build the linear model
regressor = LinearRegression()
regressor.fit(X_train, y_train)

# Predict the test set
y_pred = regressor.predict(X_test)

#Check the accuracy
print('Coefficients: ', regressor.coef_)
print('Intercept: ', regressor.intercept_)
# The mean absolute error
print("Mean absolute error: %.2f" % np.mean(abs(y_pred - y_test)))
# The mean squared error
print("Mean squared error: %.2f" % np.mean((y_pred - y_test) ** 2))

print('Variance score: %.2f' % regressor.score(X_test, y_test)) # 1 is perfect prediction

#Actual vs predicted salary
print(pd.DataFrame({'Actual': y_test, 'Predicted': y_pred}))

# Visualise the training set results
plt.figure()
plt.scatter(X_train, y_train, color='Orange', label='Training data')
plt.plot(X_train, regressor.predict(X_train), color='Blue', label='Regression line')
plt.xlabel('Years of Experience')
plt.ylabel('Salary')
plt.title('Salary vs Experience (Training set)')
plt.legend()
plt.savefig("training_set.png", bbox_inches="tight")
plt.show()

# Visualise the test set results vs predictions
plt.figure()
plt.scatter(X_test, y_test, color='Red', label='Actual (test data)')
plt.scatter(X_test, y_pred, color='Green', marker='x', s=80, label='Predicted')
plt.plot(X_train, regressor.predict(X_train), color='Blue', label='Regression line')
plt.xlabel('Years of Experience')
plt.ylabel('Salary')
plt.title('Salary vs Experience (Test set)')
plt.legend()
plt.savefig("test_vs_predictions.png", bbox_inches="tight")
plt.show()

# Predict salary for a new value, e.g. 5 years of experience
print('Predicted salary for 5 years experience: %.2f' % regressor.predict([[5]])[0])