numbers = [10, 25, 5, 75, 30]
largest = numbers[0]

for num in numbers[1:]:
    if num > largest:
        largest = num

print("Largest element:", largest)