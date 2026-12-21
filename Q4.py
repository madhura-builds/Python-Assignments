# Q4. What is the purpose of getsizeof()?
# Why is memory size different for different data types?

# The getsizeof() function returns the memory size occupied by an object in bytes.
# Memory size is different because different data types store and manage data differently.
# syntax:
from sys import getsizeof
a = 10
print(getsizeof(a)) #O/p:28
