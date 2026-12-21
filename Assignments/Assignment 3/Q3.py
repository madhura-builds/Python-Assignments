# 3.Predict the output:

# def fun():
# x = 10
# print(x)
# fun()
# print(x)

def fun():
    x = 10
    print(x)  #output: 10
fun()
print(x)   #Nameerror: name 'x' is not defined

# Reason:
# the variable x is defined inside the function fun(), 
# so it is local to that function and cannot be accessed outside of the function.
#it will only print the value of x which is inside the function fun().
#and when we try to print x outside of that function, 
#it will raise a nameerror because x is not defined in this scope.