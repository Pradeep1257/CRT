def isperfect(n):
    sum=0
    for i in range(1,n//2+1):
        if n%i==0:
            sum+=i
    return sum==n
num=int(input("Enter a number: "))
if isperfect(num):
    print(f"{num} is a perfect number.")
else:
    print(f"{num} is not a perfect number.")
    