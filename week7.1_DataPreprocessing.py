import pandas as pd
import numpy as np

# # using list
# product_data=[['e-book', 2000], ['plants', 6000], ['Pencil', 3000]] # 2d list, similar to 2d array
# indexes=[1,2,3]
# columns_name=['product', 'unit_sold']
# product_df = pd.DataFrame(data=product_data, index=indexes, columns=columns_name)
# print(product_df)


# # using dictionaries
#
# product_data={'product': ['e-book', 'plants', 'Pencil'], 'unit_sold': [2000, 5000, 3000]}
# product_df = pd.DataFrame(data=product_data)
# print(product_df)
#
# # using numpy array
# products = np.array([['','product','unit_sold'], [1, 'E-book',2000],
#                      [2, 'Plants', 6000], [3, 'Pencil', 3000]])
#
# product_pf = pd.DataFrame(data=products[1:,1:],index=products[1:,0 ],
#                           columns=products[0,1:])
# print(product_pf) # output is same as of first case

df = pd.read_csv('Data/dirtydata.csv')
# print(df.head(10))

#
# #Print information about the data:
# print(df.info())
# print(df.isna().sum())
# print(df.duplicated())

#  REMOVE ROWS THAT CONTAIN EMPTY CELLS
# new_df = df.dropna()
# print(new_df.to_string())
# print(new_df.info())

# # REPLACE EMPTY PACKAGE
# df.fillna(130)
# print(new_df.to_string())


# # filling out empty values in specific column
# updated_calories = df["Calories"].fillna(130)
# print(updated_calories.to_string())
#
# df = df.fillna({"Calories": 130, "Duration": 60})
# print(df.to_string())

# MEAN
# x = df["Calories"].mean()
# print(df["Calories"].fillna(x, inplace = True))
#
#
# # MEDIAN
# x = df["Calories"].median()
# print(df["Calories"].fillna(x, inplace = True))

# MODE
# x = df["Calories"].mode()[0]
# print(x)
# updated_calories = df["Calories"].fillna(x, inplace = False)
# print(updated_calories)

# # convert into correct form
# df['Date'] = pd.to_datetime(df['Date'], format='mixed') #since there is mixed date format we should use format style
# print(df.to_string())


# REMOVING ROWS IF DATE ROWS IS EMPTY
# empty_daterows = df.dropna(subset=['Date'], inplace = True)
# print(empty_daterows.loc[7, 'Duration'] = 45)




# # Replacing Values
# df.loc[7, 'Duration'] = 45

# for x in df.index:
#     if df.loc[x, "Duration"] > 120:
#         df.loc[x, "Duration"] = 120   #If the value is higher than 120, set it to 120




# # Removing Rows

# for x in df.index:
#     if df.loc[x, "Duration"] > 120:
#         df.drop(x, inplace = True)  #Delete rows where "Duration" is higher than 120


# Discovering Duplicates
print(df.duplicated())  #Returns True for every row that is a duplicate



# Removing Duplicates
df.drop_duplicates(inplace = True)