# 4. Write a program which accepts one number and 
# prints reverse of that number.
# Input: 123
# Output: 321

def reverseNumber(num):
    reverse = 0
    number = str(num)
    for i in range(len(number)-1,-1,-1):
        reverse = reverse * 10 + int(number[i])
    return reverse

def main():
    number = int(input("Enter a number: "))
    ans = reverseNumber(number)
    print("Reverse number: ",ans)

if __name__ == "__main__":
    main()