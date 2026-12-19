def validate_and_classify_triangle(a, b, c):
    if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
        if a == b == c:
            return "Equilateral"
        elif a == b or a == c or b == c:
            return "Isosceles"
        else:
            return "Scalene"
    else:
        return "Invalid Triangle"
a=int(input("A="))
b=int(input("B="))
c=int(input("C="))
print(validate_and_classify_triangle(a,b,c))
