start=int(input("Enter a start number: "))
end=int(input("Enter an end number: "))
count = 0
print(f"Count of numbers divisible by 5 between {start} and {end} are:")
for num in range(start, end + 1):
    if num % 5 == 0:
        print(num)
        count += 1
print(f"Total count: {count}")
