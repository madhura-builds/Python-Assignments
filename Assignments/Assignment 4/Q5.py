# 5. Predict the output:
# s = "Python"
# print(id(s))
# s = s + "3"
# print(id(s))
# Explain the reason for change / no change in id().

s = "Python"
print(id(s))   #output: 2499174207472
#print(s) output: Python
s = s + "3"
print(id(s))  #output: 2499174513616
#print(s) output: Python3

#here string is immutable,which means we cannot change the original value of string.
#first a string Python is stored in s variable and its id is printed.
#when we try to change the value of s by concatenating it with 3, 
#a new string Python3 is created and assigned to s variable.
#here two ids are different because,
#the original string is not modified istead a new string is cretaed and assigned to s variable.
