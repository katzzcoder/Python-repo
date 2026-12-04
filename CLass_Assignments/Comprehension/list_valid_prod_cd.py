
# Keep only codes that start with 'PRD' and have exactly seven characters.
# Input:  ['PRD1001', 'ABC2001', 'PRD12', 'PRD2005', 'PRD12345']
# Output: ['PRD1001', 'PRD2005']


input = ['PRD1001', 'ABC2001', 'PRD12', 'PRD2005', 'PRD12345']

output = [i for i in input if i.startswith('PRD') and len(i) == 7]

print(output)  