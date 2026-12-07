# Return only numbers greater than zero.
# Input:  [-10, 25, -5, 0, 30, -15, 45]
# Output: [25, 30, 45]

positive_result =[]
def extract_positive_numbers(result):
    for r in result:
        if r >0:
            positive_result.append(r)
    return positive_result        
extract_positive_numbers([-10, 25, -5, 0, 30, -15, 45]) 
print(positive_result)




