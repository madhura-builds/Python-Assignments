# 6. Write a program to display:
#  Data type
#  Memory address
#  Size in bytes
# of a variable entered by the user.
import sys

name = input("Enter your name: ")
print(name)
print("Data type: ", type(name))
print("Memory address: ", id(name))
print("Size in bytes: ", sys.getsizeof(name))
