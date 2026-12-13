#Q2. Differnce between 
# a = 10
# b = 10
# and 
# a = [10]
#  b = [10]
# explain using id()

a = 10
b = 10
print(id(a))
print(id(b))
# O/p:
# 140713761653960
# 140713761653960

a = [10]
b = [10]
print(id(a))
print(id(b))
# O/p:
# 2513817068992
# 2513817216512

# When two different integer variables are assigned to the same value, their IDs may be the same due to integer caching in Python. 
# However, when two different list variables are assigned to lists with the same elements, 
# their IDs will be different because lists are mutable objects and each list instantiation creates a new object in memory.
