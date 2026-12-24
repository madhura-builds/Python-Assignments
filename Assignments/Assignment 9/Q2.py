# 2. Write a program which contains one function ChkGreater() that accepts two numbers
# and prints the greater number.
# Input: 10 20
# Output: 20 is greater

def ChkGreater(value1,value2):
    if (value1 > value2):
        return value1
    else:
        return value2
    

def main():
    number1 = 10
    number2 = 20
    ans = ChkGreater(number1,number2)
    print("Greater number is: ",ans)

if __name__ == "__main__":
    main()