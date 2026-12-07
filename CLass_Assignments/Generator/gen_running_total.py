# Create a generator that generates the cumulative sum after each number in a list.
# Input: numbers = [10, 20, 30, 40, 50]
# Expected output: 10, 30, 60, 100, 150

numbers = [10, 20, 30, 40, 50]
total = 0

output = ((total := total + number) for number in numbers)

for o in output:
    print(o)