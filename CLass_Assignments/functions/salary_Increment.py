# Increase every employee's salary by 15%. Return the updated
# list of salaries.
# Input:  [20000, 30000, 45000, 50000]
# Output: [23000, 34500, 51750, 57500]
updated_Salary =[]
def salary_increment(salary):
    for s in salary:
        us = s*15/100+s
        updated_Salary.append(us)
    return updated_Salary
salary_increment([20000, 30000, 45000, 50000]) 
print(updated_Salary)





