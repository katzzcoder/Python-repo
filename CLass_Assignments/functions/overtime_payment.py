# Employees receive 500 extra if they work more than 8 hours.
# For each employee, return 500 if eligible, otherwise return 0.
# Input:  [7, 9, 8, 12, 6, 10]
# Output: [0, 500, 0, 500, 0, 500]

payment =[]
def overtime_payment(working_hours):
    for wh in working_hours:
        if wh >8:
           payment.append(500)
        else:
           payment.append(0) 
    return payment
overtime_payment([7, 9, 8, 12, 6, 10]) 
print(payment)

