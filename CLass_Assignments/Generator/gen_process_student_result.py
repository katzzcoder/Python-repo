# Create a generator that accepts a dictionary of student names and marks. Generate a tuple containing the student name, marks and result (Pass or Fail). Passing marks are 40 or above.
# Input: students = {"Rahul": 75, "Priya": 35, "Amit": 82, "Neha": 28}
# Expected output:
# ('Rahul', 75, 'Pass')
# ('Priya', 35, 'Fail')
# ('Amit', 82, 'Pass')
# ('Neha', 28, 'Fail')

students = {"Rahul": 75, "Priya": 35, "Amit": 82, "Neha": 28}

def process_Student_result():


    for m,n in students.items():
      output = (m,n,'pass' if n>40 else 'fail')
      yield output

result = process_Student_result()
for o in result:
    print(o)
  