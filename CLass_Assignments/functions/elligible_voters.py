# Return only ages that are 18 or above.
# Input:  [12, 18, 25, 16, 35, 17, 60]
# Output: [18, 25, 35, 60]

voters_list =[]
def elligible_voters(voter):
    for r in voter:
        if r >=18:
            voters_list.append(r)
    return voter        
elligible_voters([12, 18, 25, 16, 35, 17, 60]) 
print(voters_list)


