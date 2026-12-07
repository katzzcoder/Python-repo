# Remove surrounding spaces, convert city names to title case and exclude empty entries.
# Input:  ['Mumbai', ' mumbai ', 'DELHI', '', 'Pune', 'delhi', '   ']
# Output: {'Mumbai', 'Delhi', 'Pune'}

input = ['Mumbai', ' mumbai ', 'DELHI', '', 'Pune', 'delhi', '   ']

output = {i.strip().capitalize() for i in input if i.strip()}

print(output)  
