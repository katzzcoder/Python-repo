# Filter Numbers Based on Multiple Conditions
# Extract numbers divisible by 3 or 5, but not both.
# Input:  [3, 5, 10, 12, 15, 18, 25, 30, 7]
# Output: [3, 5, 10, 12, 18, 25]

input=  [3, 5, 10, 12, 15, 18, 25, 30, 7]

output = [  i for i in input if (i % 5==0) != (i % 3==0)]
print(output)