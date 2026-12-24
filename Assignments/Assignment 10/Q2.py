# 2. Write a program which accepts one number and prints sum of 
# first N natural numbers.
# Input: 5
# Output: 15

def SumOfNaturalNumber(num):
    total = 0
    for i in range(1, num+1):
        total = total + i
    return total

def main():
    number = 5
    ans = SumOfNaturalNumber(number)
    print("sum of natural numbers: ",ans)

if __name__ == "__main__":
    main()