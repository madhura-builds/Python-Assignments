# 3. Write a program which accepts two numbers and prints 
# addition, subtraction, multiplication and division.

import Q3Module

def main():
    num1 = int(input("Enter first number: "))
    num2 = int (input("Enter second number: "))

    ans = Q3Module.add(num1,num2)
    print("Addition of",num1,"and",num2,"is:",ans)
    ans = Q3Module.sub(num1,num2)
    print("Subtraction of",num1,"and",num2,"is:",ans)
    ans = Q3Module.mul(num1,num2)
    print("Multiplication of",num1,"and",num2,"is:",ans)
    ans = Q3Module.div(num1,num2)
    print("Division of",num1,"and",num2,"is:",ans)


if __name__ == "__main__":
    main()