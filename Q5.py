# Predict the output:
# a = 10
# b = 10
# print(id(a) == id(b))
# Explain why this happens.

a = 10
b = 10
print(id(a))
print(id(b))
print(id(a) == id(b))

# O/p:
# 140714462102728
# 140714462102728
# True
# Here variable a and b are assigned to the same integer value 10. 
# Here due to integer caching , both a and b point to the same memory location,
# hence their id's are same and output of id(a) == id(b) is true.