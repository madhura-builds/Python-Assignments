# What does the id() function return?
# Is the value returned by id() same for two variables holding the same value?

#id() function returns unique identifier(memory address) of an object. 
# this helps understands how python manages memory and obejct refrences.
# It proves:
# Variables store references not value.
# Immutable objects may share memory
# eg.
# a = 10
# b = 10
# print(id(a))
# print(id(b))
# here both variables id are same.