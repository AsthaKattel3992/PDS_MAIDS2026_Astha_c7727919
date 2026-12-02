import numpy as np
import pandas as pd
import ssl
ssl._create_default_https_context = ssl._create_unverified_context
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats


#Section B
# # Initial salary dataset
salary_df = pd.DataFrame({
    "Salary": [28000, 30000, 32000, 29000, 31000, 30500, 29500]
})

 # 1. Compute initial statistics
mean = salary_df["Salary"].mean()
media = salary_df["Salary"].median()
std = salary_df["Salary"].std()
skew= salary_df["Salary"].skew()

print(f"Mean: {mean:.2f},Median: {median:.2f}, Std: {std:.2f},Skewness: {skew:.2f}") # 2f disply in 2 decimal place

#Add an executive salary outlier
salary_df.loc[len(salary_df)] = 250000

print(salary_df)

#3. statistics with outlier
mean_new = salary_df["Salary"].mean()
median_new = salary_df["Salary"].median()
std_new = salary_df["Salary"].std()
skew_new = salary_df["Salary"].skew()

print(f"Mean: {mean_new:.2f}, Median: {median_new:.2f}, Std: {std_new:.2f}, Skewness: {skew_new:.2f}")



# # Section C- Normal Distribution Application

mean = 65
std_Dev = 8 # sigma
no_of_stu = 1000

#  1. Generate 1000 simulated scores
np.random.seed(42)

scores = np.random.normal(
    loc=mean,
    scale=std_Dev,
    size=no_of_stu
)

print(scores)

plt.hist(scores,linewidth=3, color='y')

plt.title("Normal Distribution Application")
plt.xlabel("Score")
plt.ylabel("Number Of Student")
plt.show() 


# 3. Calculate percentages above 80 and below 50
score_above_80 = np.mean(scores > 80) * 100
score_below_50 = np.mean(scores < 50) * 100

print(f"\n--- Normal Distribution Simulation ---")
print(f"Percentage scoring above 80: {pct_above_80:.2f}%")
print(f"Percentage scoring below 50: {pct_below_50:.2f}%")


