n=int(input("enter a positive integer:"))
s=0
while n>0:
    r=n%10
    s=s+r
    n=n//10 
print("the sum of the digits is",s)
