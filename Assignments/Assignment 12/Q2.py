# 2. Write a program which accepts one number and prints its 
# factors.
# Input: 12
# Output: 1 2 3 4 6 12

#factors are the numbers that divide a number completely and 
#gives remainder zero.

def factors(num):
    for i in range(1, num + 1):
        if num % i == 0:
            print(i)

def main():
    number = int(input("Enter a number: "))
    factors(number)

if __name__ == "__main__":
    main()