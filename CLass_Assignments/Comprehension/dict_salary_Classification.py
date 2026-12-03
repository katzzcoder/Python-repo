# - If salary is ₹50,000 or above, assign "High".
# - Otherwise, assign "Low".

employees = {
    "Rahul": 45000,
    "Priya": 75000,
    "Amit": 35000,
    "Neha": 60000,
    "John": 50000
}
salary_classification = {m: 'high' if n>=50000 else 'Low' for m,n in employees.items() }
print (salary_classification)