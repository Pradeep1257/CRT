start=int(input("Enter a start number: "))
end=int(input("Enter an end number: "))
sum=0
for num in range(start,end+1):
    if num%7==0:
        sum+=num
print(f"Sum of all numbers divisible by 7 between {start} and {end} is: {sum}")