# 3. Write a program which accepts one number and prints square of that number.
# Input: 5
# Output: 25

def square(number):
    sqre = number * number
    return sqre

def main():
    number = int(input("Enter a number: "))
    ans = square(number)
    print("Square of a",number,"is:",ans)

if __name__ == "__main__":
    main()