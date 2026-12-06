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
# DIABETIC SYSTEM USED BY DOCTOR TO IDENTIFY DIEBIETIC PATIENT
#
# INPUT:Doctor enter all patient record (Pregnancies Glucose BloodPressure SkinThickness Insulin BMI DiabetesPedigreeFunction Age)
#
# BLACKBOX: doctor click "find outcome" button. The backend server loads. "finalized_model.sav" model get used and produce output
#
# IF use have outcome 1 - classify it as HIGH RISK, 0 AT LOW RISK


# TASK2

dataframe = pd.read_csv('Data/AirQualityUCI.csv')

array = dataframe.values
X = array[:,0:5]
Y = array[:, 5]
test_size = 0.33
seed = 7 #used to initialize a random number generator

X_train, X_test, Y_train, Y_test = model_selection.train_test_split(X, Y,
test_size=test_size, random_state=seed)
