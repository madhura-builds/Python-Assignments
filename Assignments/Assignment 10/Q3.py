# 3. Write a program which accepts one number and prints factorial 
# of that number.
# Input: 5
# Output: 120

#factorial: multiply each digit starting from 1 to that number 
# eg. number = 5 factorial is 1*2*3*4*5=120

def factorial(num):
    fact = 1
    for i in range(1,num+1):
        fact = fact *i
    return fact

def main():
    number = int(input("Enter a number: "))
    ans = factorial(number)
    print("Factorial of",number,"is:",ans)

if __name__ == "__main__":
    main()