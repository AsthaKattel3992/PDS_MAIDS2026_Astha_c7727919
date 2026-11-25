# with open(r"C:\Users\c7727919\OneDrive - Leeds Beckett University\MSc._AI_and_Data_Science\Semester1\PDS\PycharmProjects\Week5_tutorial_files\MyFile1.txt", "r") as f:
#     data = f.read()
#     print(data)


# write in file
file1 = open("Data/Myfile1.txt", "w") # w create if there is no any file of that name and able to write on it
L = ["This is Delhi \n","This is Paris \n","This is London \n"]
file1.writelines(L)
file1.close()

#read new edited file
file1 = open("Data/Myfile1.txt", "r")
print(file1.read())

# file1.seek(0)
print("This is the output of readline")
print(file1.readline()) # to print 1st line
print(file1.readline()) # Reads line 2

file1.seek(0) # seek is used to go to the beginning and again print line from beginning
print(file1.readline())

print(file1.readline(5)) # this reads 5 letter


print(file1.readlines())

