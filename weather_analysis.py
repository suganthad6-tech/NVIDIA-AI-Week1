data = [10, 20, 10, 30, 20, 10, 40]

frequency = {}

for value in data:
    if value in frequency:
        frequency[value] += 1
    else:
        frequency[value] = 1

print("Data Frequency:")

for key, count in frequency.items():
    print(key, ":", count)