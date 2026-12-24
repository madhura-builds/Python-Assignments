# 2.Write a program which accepts one number and prints count of digits
# in that number.
# Input: 7521
# Output: 4

def numberCount(num):
    count = 0
    for i in range(0, len(str(num)), 1):     #start from 0th index, till len of number and step 1
        count = count + 1
    return count

def main():
    number = int(input("Enter a number: "))
    ans = numberCount(number)
    print("Number of digits in",number,"is:",ans)

if __name__  == "__main__":
    main()

# we used len(str(num)) to calculate the len of number that is it will count 
# the number of digits in a number. 
# Since we cannot directly count the number of digits of number
# we have to first convert it to string to count the characters and 
# the digits behaves as a character. 

