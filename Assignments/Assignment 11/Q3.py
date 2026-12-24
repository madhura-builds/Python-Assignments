# 3. Write a program which accepts one number and prints sum of digits.
# Input: 123
# Output: 6

def sumOfDigits(num):
    sum = 0
    for i in range(len(str(num))):
        sum = sum + int(str(num)[i])
    return sum

def main():
    number = int(input("Enter a number: "))
    ans = sumOfDigits(number)
    print("Sum of digits of",number,"is:",ans)

if __name__ == "__main__":
    main()