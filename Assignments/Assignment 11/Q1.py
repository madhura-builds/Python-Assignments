# 1. Write a program which accepts one number and 
# checks whether it is prime or not.
# Input: 11
# Output: Prime Number

def chkPrime(num):
    if num <= 1:
        return False
    for i in range(2,num):
        if num % i == 0:
            return False
    return True

def main():
    number = int(input("Enter a number: "))
    ans = chkPrime(number)
    if ans:
        print(number,"is prime number.")
    else:
        print(number,"is not prime number.")

if __name__ == "__main__":
    main()