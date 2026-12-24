# 5. Write a program which accepts one number and checks whether 
# it is divisible by 3 and 5
# Input: 15
# Output: Divisible by 3 and 5

def ChkDivisibility(number):
    if (number % 3 == 0) & (number % 5 == 0):
        return "Number is divisible by 3 and 5."
    else:
        return "Number is not divisible by 3 and 5."

def main():
    number = 15
    ans = ChkDivisibility(number)
    print(ans)


if __name__ == "__main__":
    main()