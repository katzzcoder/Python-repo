# Normalize Customer Names
# Remove leading and trailing spaces from each name, convert it to title case and exclude empty names.
# Input:  ['  rahul ', '', 'PRIYA', ' amit ', '   ', 'neha']
# Output: ['Rahul', 'Priya', 'Amit', 'Neha']

input=  ['  rahul ', '', 'PRIYA', ' amit ', '   ', 'neha']
output = [ i.capitalize().strip() for i in input if i.strip()]
print(output)