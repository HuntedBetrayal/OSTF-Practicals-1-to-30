items = [1, 2, 2, 3, 3, 3, 4]
frequency = {}

for item in items:
    if item in frequency:
        frequency[item] += 1
    else:
        frequency[item] = 1

print("Frequency of elements:", frequency)