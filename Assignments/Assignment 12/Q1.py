# 1. Write a program which accepts one character and 
# checks whether it is vowel or
# consonant.
# Input: a
# Output: Vowel

def chkVowel(ch):
    if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u':
        return True
    else:
        return False

def main():
    character = (input("Enter a character: "))
    ans = chkVowel(character)
    if ans:
        print("Character is a vowel.")
    else:
        print("Character is not vowel.")

if __name__ == "__main__":
    main()