# Create a generator that generates only employee names containing more than five characters.
# Input: employees = ["Raj", "Priyanka", "Amit", "Sakshi", "Alexander"]
# Expected output: 'Priyanka', 'Sakshi', 'Alexander'

employees = ["Raj", "Priyanka", "Amit", "Sakshi", "Alexander"]
output = (i for i in employees if len(i)>5 )
print(output)
for o in output:
    print(o)