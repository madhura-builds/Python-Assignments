# 3. Write a program which accepts one number and checks whether it is perfect number or
# not.
# Input: 6
# Output: Perfect Number

#the number is a perfect number when the sum of factors of that number is 
# equal to that number.

def chkPerfect(num):
    total = 0
    for i in range(1, num):
        if num % i == 0:
            total = total + i
    if total == num:
        print("Number is perfect number.")
    else:
        print("Number is not perfect number.") 

def main():
    number = int(input("Enter a number: "))
    chkPerfect(number)

if __name__ == "__main__":
    main()