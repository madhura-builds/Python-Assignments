# 4. Write a program which accepts one number and 
# prints cube of that number.

def cube(number):
    ans = number * number * number
    return ans

def main():
    number = int(input("Enter a number: "))
    ans = cube(number)
    print("Cube of",number,"is:",ans)

if __name__ == "__main__":
    main()
    