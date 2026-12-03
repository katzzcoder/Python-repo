# Find unique skills that appear in both lists, ignoring letter case. Use set comprehension; do not use the intersection() method.
# Input:  skills1 = ['Python', 'SQL', 'Excel', 'python']
#         skills2 = ['sql', 'Power BI', 'PYTHON']
# Output: {'python', 'sql'}

skills1 = ['Python', 'SQL', 'Excel', 'python']
skills2 = ['sql', 'Power BI', 'PYTHON']

output = set(skills1.union(skills2))

print(output)  