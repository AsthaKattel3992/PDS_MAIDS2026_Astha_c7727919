import ssl
ssl._create_default_https_context = ssl._create_unverified_context

import pandas as pd
import seaborn as sns
df = sns.load_dataset('tips')
print(df.head())

# print(df.shape)
# print(df.columns)
# print(df.dtypes)
# print(df.info())
#
# print(df[['total_bill', 'tip', 'day', 'time']].head())
#
# print(df.iloc[0])
# print(df.iloc[10:20])
# print(df.loc[0:5, ['total_bill', 'tip']])

# print(df.tail())
# print(df.loc[20:30, ['total_bill', 'size']])



# print(df[df['day'] == 'Sun'])
# print(df[(df['day'] == 'Sun') & (df['total_bill'] > 20)])
#
# print(df.query("day == 'Sun' and total_bill > 20"))

# print(df[(df['time'] == 'Dinner') & (df['total_bill'] > 25)])
# print(df.query("time == 'Dinner' and total_bill > 25").shape)


# # PART5
# print(df.describe())

# print(df.groupby('day')['tip'].mean())

# print(df.groupby('sex')[['total_bill', 'tip']].mean())

# # MINI_CHALLANGE

# avg_tip_for_eachday= (df.groupby('day')['tip'].mean())
# print(avg_tip_for_eachday)

# max_avg_tip = avg_tip_for_eachday.idxmax()
# print (max_avg_tip)


avg_total_bill = (df.groupby('time')['total_bill'].mean())
print(avg_total_bill)

highest_total_bill_pertime = avg_total_bill.idxmax()
print(highest_total_bill_pertime)
