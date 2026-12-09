import pandas as pd
import numpy as np
import seaborn as sns

df = sns.load_dataset('titanic')
print(df.head(20))


# print(df.shape)

# print(df.columns)

# print(df.head(5))


# # TASk 2
# # print(df.isna().sum(axis=0))

# # clmn_contain_missing_values = (df.columns[df.isna().any()])
# # print(clmn_contain_missing_values)


# df.isna().sum()
# df['age'] = df['age'].fillna(df['age'].median())
# print(df['age'] )



# # TASk3 

# Survival_rate_sex = df.groupby('sex')['survived'].mean()
# print(Survival_rate_sex)

# Survival_rate_class = df.groupby('class')['survived'].mean()
# print(Survival_rate_class)

# Survival_rate_emabarktown = df.groupby('embark_town')['survived'].mean()
# print(Survival_rate_emabarktown)



# # TASK4
# female_in_1st_class = df.query("sex =='female' and pclass == 1").shape[0]
# print(female_in_1st_class)

# survival_rate_of_children = df.query(" who == 'child' and alive == 'yes'").shape[0]
# print(survival_rate_of_children)

# survival_rate_of_male = df.query("sex == 'male' and pclass == 3").shape[0]
# print(survival_rate_of_male)


# # TASK5


# df['age_group'] = 'adult'

# df.loc[df['age'] < 16, 'age_group'] = 'child'

# print(df[['age', 'age_group']])

# survived_child  = df.query("age_group == 'child' and alive == 'yes'").shape[0]
# print(survived_child)

# survival_rate_for_children = (survived_child / ((df.query(" age_group == 'child' ").shape[0]))) * 100
# print(survival_rate_for_children)


# # TASK6

# summary_table = df.groupby(['class', 'sex']).agg(
#     passenger_count=('alive', 'count'),
#     survival_rate=('survived', 'mean')
# )

# summary_table = summary_table.sort_values(
#     by='survival_rate', ascending=False   # pandas does not use descending, so we have to make ascending false or true
# )

# print(summary_table)


# TASK7
final_df = df.groupby(['sex', 'class']).agg(
    passenger_count=('survived', 'count'),
    survival_rate=('survived', 'mean')
).reset_index() #to seperate sex and clss colum

final_df = final_df.sort_values(
    by='survival_rate',
    ascending=False
)
print(final_df)
