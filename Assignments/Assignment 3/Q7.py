# 7. Predict the output:
# a = 5
# print(type(a))
# a = 5.5
# print(type(a))
# a = "Python"
# print(type(a))
# What Python feature does this demonstrate?

a = 5
print(type(a))  #Output: <class 'int'>
a = 5.5
print(type(a))   #output:<class 'float'>
a = "Python"
print(type(a))   #output: <class 'str'>

#here same variable a is used to store different type of data(int, float, string) 
#this demonstrates the feature of dynamic typing, which means that the type of 
#a variable can be changed at runtime based on the value assigned to it.