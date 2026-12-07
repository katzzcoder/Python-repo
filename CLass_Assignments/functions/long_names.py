# Return only names containing more than five characters.
# Input:  ['Amit', 'Priyanka', 'Rahul', 'Sneha', 'Anjali']
# Output: ['Priyanka', 'Anjali']

long_name_list =[]
def long_names(full_name_list):
    for r in full_name_list:
        if len(r) >5:
            long_name_list.append(r)
    return long_name_list        
long_names(['Amit', 'Priyanka', 'Rahul', 'Sneha', 'Anjali']) 
print(long_name_list)



