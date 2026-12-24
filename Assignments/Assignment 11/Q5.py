# 5. Write a program which accepts one number and checks whether it is palindrome or not.
# Input: 121
# Output: Palindrome

def chkPalindrome(num):
    reverse = 0
    number = str(num)
    for i in range(len(number)-1,-1,-1):
        reverse = reverse * 10 + int(number[i])
    if num == reverse:
        return True
    else:
        return False

def main():
    number = int(input("Enter a number: "))
    ans = chkPalindrome(number)
    if ans:
        print("Number is palindrome.")
    else:
        print("Number is not palindrome.")

if __name__ == "__main__":
    main()