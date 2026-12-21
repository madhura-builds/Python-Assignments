# 3. Predict the output:
# lst = [10, 20, 30]
# tpl = (10, 20, 30)
# lst[0] = 100
# tpl[0] = 100
# Which line will raise an error and why?

lst = [10,20,30]  #this is list which is mutable, we can change the value of it
tp1 = (10,20,30)  #this is tuple which is immutable, we cannot change the value of it.
lst[0] = 100      #here in list, we cahnge the first element of list from 10 to 100, which is allowed.
tp1[0] = 100    #here in tuple, we are trying to change the value of first elemet from 10 to 100, which is not allowed.

#here, when we try to change the value of tuple it will raise the error,
# "TypeError: 'tuple' object does not support item assignment" because 
#tuples are immutable we can't change the value of it.