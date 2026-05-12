start=int(input("Enter a start number: "))
end=int(input("Enter an end number: "))
palindrome=0
for num in range(start,end+1):
    temp=num
    rev=0
    while temp>0:   
        dig=temp%10
        rev=rev*10+dig
        temp=temp//10   
    if num==rev:
        palindrome+=1
print(f"Count of palindromes between {start} and {end} are: {palindrome}")
