# Find unique skills that appear in both lists, ignoring letter case. Use set comprehension; do not use the intersection() method.
# Input:  skills1 = ['Python', 'SQL', 'Excel', 'python']
#         skills2 = ['sql', 'Power BI', 'PYTHON']
# Output: {'python', 'sql'}

skills1 = ['Python', 'SQL', 'Excel', 'python']
skills2 = ['sql', 'Power BI', 'PYTHON']

skills1_lower = {skill.lower() for skill in skills1}
print(skills1_lower)
skills2_lower = {skill.lower() for skill in skills2}
print(skills2_lower)
Output = {i for i in skills1_lower if i in skills2_lower}

print(Output) 

