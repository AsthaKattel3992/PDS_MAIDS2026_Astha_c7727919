# Save Model Using Pickle
import pandas as pd
from sklearn import model_selection
from sklearn.linear_model import LogisticRegression
from sklearn.linear_model import LinearRegression
import pickle

# dataframe = pd.read_csv('Data/diabetes.csv')
#
# array = dataframe.values
# X = array[:,0:8]
# Y = array[:,8]
# test_size = 0.33
# seed = 7 #used to initialize a random number generator
#
# X_train, X_test, Y_train, Y_test = model_selection.train_test_split(X, Y,
# test_size=test_size, random_state=seed)
#
# # Fit the model on training set
# model = LogisticRegression(solver='lbfgs', max_iter=1000)
# model.fit(X_train, Y_train)
#
# # save the model to disk
# filename = 'finalized_model.sav'
# pickle.dump(model, open(filename, 'wb')) #Save trained model file as finalized_model.sav, to send file to others
#
# loaded_model = pickle.load(open(filename, 'rb'))
# result = loaded_model.score(X_test, Y_test)
# print(result)




# TASK1
# A data scientist trains a model on the diabetes dataset and gives me the pickle file. 
# As the software engineer, I don't need to know how the model works inside. I just load it with pickle.load() and use it as a black box.
# I would build a simple web app where user enters their details, such as glucose, blood pressure, BMI and age, into a form.
# When they press "Check", the app passes these values to model.predict() and shows "High risk of diabetes"
# or "Low risk of diabetes" on the screen.
# This saves time because the model is trained only once and the app can reuse it many times. 
# One risk is that pickle files can run harmful code, so we should only load pickle files from people we trust.



# TASK2

# dataframe = pd.read_excel('Data/AirQualityUCI.xlsx')
dataframe = pd.read_csv('Data/AirQualityUCI.csv', sep=';', decimal=',')

dataframe = dataframe.iloc[:, 0:15].dropna()
array = dataframe.values
X = array[:,3:15]
Y = array[:,2]
test_size = 0.33
seed = 7
X_train, X_test, Y_train, Y_test = model_selection.train_test_split(X, Y, test_size=test_size, random_state=seed)

# train regression model
linear_model = LinearRegression()
linear_model.fit(X_train, Y_train)

# summary of the model
print('Model intercept :', linear_model.intercept_)
print('Model coefficients : ', linear_model.coef_)
print('Model score : ', linear_model.score(X_test, Y_test))

# save the model to disk
with open("linear_regression.pkl", "wb") as f:
    pickle.dump(linear_model, f)

# load the model from disk
with open("linear_regression.pkl", "rb") as f:
    unpickled_linear_model = pickle.load(f)

# summary of the model
print('Model intercept :', unpickled_linear_model.intercept_)
print('Model coefficients : ', unpickled_linear_model.coef_)
print('Model score : ', unpickled_linear_model.score(X_test, Y_test))

