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
Size of dataset is 34192 rows and 11 columns. Target Column is "isFraud", where 1 indicates the transaction was Fraud and 0 indicate transaction is normal.

LIBRARIES
LANGUAGE: Python 3
Visualization: matplotlib, Seaborn
Data Manipulation: Numpy, Pandas
Machine Learning And Serialization: S