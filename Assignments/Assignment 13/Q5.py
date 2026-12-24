# # 5. Write a program which accepts marks and displays grade.
# # Condition Example:
# # • ≥ 75 → Distinction
# # • ≥ 60 → First Class
# # • ≥ 50 → Second Class
# # • < 50 → Fail


def displayGrades(marks):
     if marks >= 75:
         print("Distinction.")
     elif marks >= 60:
         print("First class.")
     elif marks >= 50:
         print("Second class.")
     else:
         print("Fail.")

def main():
    marks = int(input("Enter marks: "))
    displayGrades(marks)


if __name__ == "__main__":
    main()