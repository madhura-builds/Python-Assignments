# 2. Write a program which accepts radius of circle and prints area of circle.

def area(radius, Pi = 3.14):
    area = 0
    area = Pi * radius * radius
    return area

def main():
    radius = int(input("Enter radius of circle: "))
    ans = area(radius)
    print("Area of circle is:",ans)

if __name__ == "__main__":
    main()