Hello,

My name is Astha Kattel(StudentId - c7727919) from Masters Course - AI and Data Science.
<<<<<<< HEAD
And this is my lab work files of every weeks, which is also first assignment for module "Programming for Data Science".
=======
And this repository contains all my lab work files of every weeks, which is also first assignment for module "Concepts and Technologies of Artificial Intelligence".

This Repository have all 10 chapters according to week, which contain Coding and Practical exercise.

WEEK 1 – Style Guides, Scripts, Imports
        Get familiar with Python style(PEP 8), wrote python Script and get knowledge about software and packages of python.

WEEK 2 – Working with NumPy
        Get knowledge about Numpy, vectorization, Created NumPy arrays, used indexing and slicing, compute statistical summary and apply numpy to realistic data problems.

WEEK 3 – Pandas and Dataframe
        Learned about Pandas, load and inspect dataset, filter records , create new derived columns and summarized datasets. Also looked into GitHub Commands.
        
WEEK 4 – Measures of Central Tendency
        Evaluating Measures of Central Tendancy, Dispersion, Skewness, Correlation and Normal Distributions. Analyse the impact of outliers on mean, median and skewness.

WEEK 5 - Reading Week (-Revision Week so, does not have any exercise to complete)

WEEK 6 – Data loading and writing
        Reading and Writing Files in Python, using exception Handeling, Import Dataset and perform Validation Checks, and export dataset to CSV, Excel, JSON Formats.

WEEK 7 – Data preprocessing and Visualization
        Data Cleaning, Handeling Misssing Values, Imputation Methods, Generating and customizing Data Plots with Seaborn /Matplotlib.

WEEK 8 – ML in Python
        Linear Regression ( Data PreProcessing, Splitting the dataset into Training and Testing Set, Build a linear model, checking accuracy)

WEEK 9 – Model serialization and packaging
        Saved and load trained Model using Pickle 

WEEK 10 – Model deployment GUI
        Learn a bout Gradio, Build GUI using Gradio for machine learning Model

>>>>>>> 096f60c (Split week 4 into 4.1 and 4.2, update week 6 and ReadMe, add exercise data)


#SETUP AND INSTALLATION

Prerequisites
Python: 3.14.2 
IDE: PyCharm or VS code
Git

1. To verify if python is installed:
python --version
git --version

2. clone the Repository
git clone https://github.com/AsthaKattel3992/PDS_MAIDS2026_Astha_c7727919.git
cd PDS_MAIDS2026_Astha_c7727919

3. Install required libraries:
NumPy
Pandas
matplotlib
seaborn
scikit-learn

4.Run the Code

Go to the exact path of code
Open and run the script 

note: Project must be inside Project Folder

example:
python .\week1_code_quality_1.1.py


___________________________________________________________________________________________________________________________________

# PROJECT

Choosen Case Study: Financial Fraud Detection

AIM
To build ML model using Gradio that predict whether a mobile money transactions is fraudulent or not.

DATASET

For Financial Detection Dataset is provided named as "Financial_Transactions.csv", whose original data is derived from a simulator named PaySim(African country).
Dataset have transaction types: CASH-IN, CASH-OUT, DEBIT, PAYMENT, and TRANSFER. 
Size of dataset is 24192 rows and 11 columns. Target Column is "isFraud", where 1 indicates the transaction was Fraud and 0 indicate transaction is normal.

LIBRARIES
LANGUAGE: Python 3
Visualization: matplotlib, Seaborn
Data Manipulation: Numpy, Pandas
Machine Learning And Serialization: Pickle, Scikit-learn
UI : Gradio

Method
1. Load the data
The load_data() function reads the CSV file with pandas and prints the number of rows and columns.

2. Check the data
The program prints the first rows, the missing values and the number of fraud cases. There are 15,979 normal and 8,213 fraud transactions.

3. Clean the data
Column Dropped Since, many rows does not have Transaction type and It is sensiitve value to fill out random values on it.

There are many negative values. Balance cannot be negative. so, treated it as missing value

Two columns nameOrig and nameDest contains value which is different form each other. so there is no any pattern to learn. That is why it is deleted.

"Amount Category" has just label (High, Medium, Low) of "Amount" column. Since it addup no new information "Amount Category" is deleted.

This leaves 18,272 rows.

4. Explore the data
The mean, median and skew show that a few very large transactions pull the average up. Fraud only happens in two types: TRANSFER (75.81%) and CASH_OUT (42.57%).

5. Preparing the Features

"amount" and the four balances have a  used log to make the numbers smaller and therefore they won’t affect the model too much.

"type" is changed to 0(Normal Transaction) and 1(Fraud Transaction). Since, the model can’t read words.

Seperate Feature abd Target Variable.

6. Splitting the Data
67% is used for Training and 33% for Testing.
Random_state=7 means the same split each time.


7. Training the Model
A logistic regression model was used as it was easy to explain and suited a Yes/No answer.


8. Testing and Saving the Model
The model was then tested against unseen data and saved using pickle so that the app could use it.


CHARTS

Fraud Count  - How many transactions are normal or fraud.
Transactions By Type - Which Type Contain Fraud
Correlation Heatmap - How the number columns are related
Confusion Matrix - Right or Wrong Prediction

RESULTS
Accuracy 0.97%
Precision 0.993%
Recall 0.97%
F1-Score 0.95%

Web app
The gradio app takes the details of a transaction and tells if it looks like fraud, giving the % chance that it is fraud.


Limitations
The data comes from a simulator therefore the results might be different in real life.
When all the rows that had a missing value were removed then 24% of the data was lost.

Conclusion
Logistic regression seemed to work well on this dataset and did not miss many frauds. The transaction type was a good indicator as all the fraud was either TRANSFER or CASH_OUT. 
Other models should be tried and the missing values could be filled rather than deleted.

____________________________________________________________________________________________________________________________________________

AUTHOR
Astha Kattel
GitHub: https://github.com/AsthaKattel3992