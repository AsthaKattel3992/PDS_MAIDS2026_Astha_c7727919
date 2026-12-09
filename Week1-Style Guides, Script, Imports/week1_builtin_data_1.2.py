import pandas as pd
import seaborn as sns

# # TASK 2
iris = sns.load_dataset('iris')

# print (iris.head(20))

# #TASK 3
# print (iris.shape)
# print (iris.columns)
# print (iris.dtypes)
# # print (iris.info())
# # OR
# iris.info()

# # TASK 4
# print(iris.iloc[0])

# print(iris.iloc[10:20])

# print(iris[['sepal_length', 'petal_length']])

# # TASK 5

# setosa = iris[iris['species'] == 'setosa']
# print(setosa)
# print("Records where species is setosa:", len(setosa))

# long_sepals = iris[iris['sepal_length'] > 5]
# print(long_sepals)
# print("Records where sepal_length > 5:", len(long_sepals))

# setosa_with_long_sepal = iris[(iris['species'] == 'setosa') & (iris['sepal_length'] > 5)]
# print(setosa_with_long_sepal )
# print("Records satisfying both conditions:", len(setosa_with_long_sepal))

# # TASK 6

# print(iris.isna().sum())