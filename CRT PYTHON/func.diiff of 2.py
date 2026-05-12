def diff2(a, b):
    if a > b:
        return a - b
    else:
        return b - a

a = int(input("enter the first number:"))
b = int(input("enter the second number:"))
print("the difference of", a, "and", b, "is", diff2(a, b))

def sub(a,b):
    return a-b
a = int(input("enter the first number:"))
b = int(input("enter the second number:"))
print("the difference of",a,"and",b,"is",sub(a,b))
