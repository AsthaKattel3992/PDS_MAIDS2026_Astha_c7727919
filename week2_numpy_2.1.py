import numpy as np
from numpy import pi 
# # TASK 1
# a = np.array([2, 3, 4]) 
# print(a) 
# print(a.dtype) 

# b = np.array([1.2, 3.5, 5.1]) 
# print(b.dtype) 


# # TASK 2
# c = np.array([[1, 2], [3, 4]], dtype=complex) 
# print(c) 

# print(c.ndarray)

# # TASK 3
# zeros = np.zeros((3, 4)) 
# print(zeros)

# ones = np.ones((2, 3), dtype=np.int16) 
# print(ones)

# empty = np.empty((2, 3)) 
# print(empty)

# # Task 4
# print(np.arange(10, 30, 5) )

# print(np.linspace(0, 2, 9) )


# # MINI EXERCISE
# # Creating 100 points between 0 and 2π and compute sine: 

# x = np.linspace(0, 2 * pi, 100) 

# y = np.sin(x) 
# print (y)

# a = np.array([20, 30, 40, 50]) 
# print(a)


# b = np.arange(4) # This creates numbers starting from 0, stopping before 4.
# print(b)

# # vectorrize operation example

# Total_value = a + b
# print(Total_value)

# # Task 5: Elementwise arithmetic 

# print (a - b) 

# print (b ** 2) 

# print (10 * np.sin(a) )



# # Task 6: Matrix multiplication 

# A = np.array([[1, 1], [0, 1]]) 

# B = np.array([[2, 0], [3, 4]]) 

# print (A * B)     # elementwise 

# print (A @ B )    # matrix product 

 
# # Axis-Based Computation  

# b = np.arange(12).reshape(3, 4) 

# print(b) 


# # Task 7: Axis operations 

# print(b.sum(axis=0) ) # column sums 

# print(b.min(axis=1)  ) # row minimums 

# print(b.cumsum(axis=1))



# # Indexing, Slicing & Masking  

# a = np.arange(10) ** 3 
# print(a)

# # TASK 8

# print(a[2]) 

# print (a[2:5]) 

# print(a[:6:2] )

# print (a[::-1] )

# # Boolean masking 

# print(a[a > 100] )


# # TASK 9: 2D INDEXING

# def f(x, y): 

#     return 10 * x + y 

# b = np.fromfunction(f, (5, 4), dtype=int) 

# print(b[:, 1] )

# print (b[1:3, :]) 

# # Shape Manipulation & Restructuring  

# a = np.floor(10 * np.random.random((3, 4))) 
# print(a)



# # TASK 10
# print(a.shape )

# print(a.ravel() )

# print(a.reshape(6, 2) )


# # Task 11: Stacking & splitting 

# print(np.vstack((a, a)) )

# print(np.hstack((a, a)) )

# print(np.hsplit(a, 2) )


# # MINI CASE STUDY
# # Scenario: Sensor data (engineering & DS crossover) 

# sensor = np.array([ 

#     [21.5, 22.1, 21.9], 

#     [20.9, 21.3, 21.0], 

#     [22.4, 22.8, 23.0] 

# ])

# # Mean temperature per sensor 
# print(sensor.mean(axis=1))

# # Max temperature overall 
# print(sensor.max())

# # Normalise readings 
# normalised = (sensor - sensor.min()) / (sensor.max() - sensor.min())
# print(normalised)

# # Identify readings > mean 
# mean_temp = np.mean(sensor)
# print(sensor > mean_temp)

# Challenge: 

# data = np.random.randint(0, 100, size=(10, 5)) 


# # Find column means 
# column_mean = np.mean(data, axis=0)
# print(column_mean)

# # Zero-center the data 
# Zero_center_data = (data - column_mean)
# print(Zero_center_data)

# # Extract values > 1 standard deviation 
# standard_deviation  = np.std(data)

# Value_Greater_than_1SD = data[data > standard_deviation]
# print(Value_Greater_than_1SD)


# Explain result in comments 
# Column means -> the average value for each of the 5 columns.
# Zero-centering -> means subtracting each column's mean from its values.
# Extract values > 1 standard deviation  ->  Finding SD and filtering SD which is greater than 1