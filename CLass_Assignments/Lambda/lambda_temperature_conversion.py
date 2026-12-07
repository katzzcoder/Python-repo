# Convert each temperature from Celsius to Fahrenheit.
# Formula: Fahrenheit = (Celsius * 9 / 5) + 32
# Input:  [0, 10, 25, 30, 100]
# Output: [32, 50, 77, 86, 212]

input = [0, 10, 25, 30, 100]

output =list(map(lambda i: (i*9 / 5 + 32), input))

print(output)