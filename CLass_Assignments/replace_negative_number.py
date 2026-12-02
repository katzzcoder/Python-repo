# Replace every negative number with 0. Keep all other numbers unchanged.
# Input:  [10, -5, 20, -8, 0, 15]
# Output: [10, 0, 20, 0, 0, 15]


final_list = [10, -5, 20, -8, 0, 15]

def replace_negative_number(updated_list):
    for f in updated_list:
        if f <0:
           #print(updated_list.index(f))
           #updated_list.index(f) = 0
    return updated_list

replace_negative_number(final_list) 
print(final_list)
