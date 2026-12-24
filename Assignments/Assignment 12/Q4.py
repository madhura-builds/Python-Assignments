# 4. Write a program which accepts one number and prints that many numbers
# starting from 1.
# Input: 5
# Output: 1 2 3 4 5

def displayNumber(num):
    for i in range(1, num+1):
        print (i)

def main():
    number = int(input("Enter a number: "))
    displayNumber(number)
    # print(ans)

if __name__ == "__main__":
    main()