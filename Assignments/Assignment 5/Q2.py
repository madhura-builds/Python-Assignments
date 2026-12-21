# 2. Predict the output:
# b = bytes([65, 66, 67])
# print(b)
# Explain how numbers are converted internally.

b = bytes([65,66,67])
print(b)  #output: b'ABC'

#in Python, bytes data type represents an immutable sequence of bytes.
# bytes() converts the number to it's corresponding ASCII character.
#for example, 65 is converted into 'A', 66 is converted into 'B', 
#67 is converted into 'C' and the output is b'ABC'.
#here b indicates byte object.