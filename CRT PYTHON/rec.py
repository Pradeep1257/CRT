def areat(a,b,c):
    s=(a+b+c)/2
    area=(s*(s-a)*(s-b)*(s-c))**0.5
    return area
a=int(input("Enter the first side of the triangle: "))
b=int(input("Enter the second side of the triangle: "))
c=int(input("Enter the third side of the triangle: "))
print("The area of the triangle is:", areat(a,b,c), "sq. units")
