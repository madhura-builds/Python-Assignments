# 5. What is difference between print() and return in python.
# explain with function example
# Ans: In Python, print() is used to display something string format message 
# on the screen,
# while return sends a value back from a function so you can use it later

# Using print() 
a = "Hello"
print(a)


# Using return inside a function
def add(a, b):
    return a + b

result = add(10, 20)

print("Result:", result)