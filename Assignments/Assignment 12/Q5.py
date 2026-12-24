# 5. Write a program which accepts one number and prints that many numbers in reverse
# order.
# Input: 5
# Output: 5 4 3 2 1

def reverseNumber(num):
    for i in range(num,0,-1):
        print(i)

def main():
    number = int(input("Enter a number: "))
    reverseNumber(number)

if __name__ == "__main__":
    main()