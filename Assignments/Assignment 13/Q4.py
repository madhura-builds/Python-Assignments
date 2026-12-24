# 4. Write a program which accepts one number and prints binary equivalent.

def binaryNumber(num):
    binary = ""
    if num == 0:
        return 0
    while num > 0:
        remainder = num % 2
        binary = str(remainder) + binary
        num = num // 2

    return binary


def main():
    number = int(input("Enter a number: "))
    ans = binaryNumber(number)
    print("Binary version of",number,"is:",ans)

if __name__ == "__main__":
    main()