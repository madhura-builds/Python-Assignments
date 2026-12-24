# 5.Write a program which accepts one number and prints all odd numbers
#  till that number.

def oddNumber(num):
    for i in range(1,num +1):
        if (i % 2 != 0):
            print(i)


def main():
    number = int(input("Enter a number: "))
    oddNumber(number)

if __name__ == "__main__":
    main()
