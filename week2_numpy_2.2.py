import numpy as np
from numpy.ma.extras import average

scores = np.array([
[55, 62, 71, 68],
[78, 85, 88, 90],
[45, 50, 48, 52],
[90, 92, 94, 96],
[60, 65, 70, 75]
])

# # row data =numb of students
# # column= assesment

# TASK 1
# print(scores.shape)


# # TASK 2
# print(average(scores, axis=1))

# print(average(scores, axis=0))


# # TASK3
# Student_assesment = np.all(scores >= 40, axis=1)
# print(Student_assesment)

# No_of_Stduent_passsed = np.sum(Student_assesment)
# print(No_of_Stduent_passsed)



# # TASK4 -High Performers
# Distinction_on_average = scores.mean(axis=1)>=70
# print(Distinction_on_average)

# avg_scores = scores.mean(axis=1)
# print(avg_scores[avg_scores >= 70])


# # TASK5 - Normalisation

# Normalised_score = (scores-scores.min()) / (scores.max()-scores.min())
# print(Normalised_score)


# TASK6 - Data Filtering
overall_mean = scores.mean()
filtered_scores = scores[scores > overall_mean]
print(filtered_scores)

print(np.count_nonzero(scores > scores.mean()))