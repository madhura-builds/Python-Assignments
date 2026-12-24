# 1. Write a program which accepts length and width of rectangle and 
# prints area.

def area(length,breadth):
    area = 0
    area = length * breadth
    return area

def main():
    length = int(input("Enter length of rectangle: "))
    breadth = int(input("Enter breadth of rectangle: "))
    ans = area(length,breadth)
    print("Area of rectangle is:",ans)

if __name__ == "__main__":
    main()