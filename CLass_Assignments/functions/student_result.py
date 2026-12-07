# Return 'Pass' for marks of 40 or above and 'Fail' otherwise.
# Input:  [35, 67, 28, 90, 40, 55]
# Output: ['Fail', 'Pass', 'Fail', 'Pass', 'Pass', 'Pass']

str_result =[]
def student_result(result):
    for r in result:
        if r >=40:
            str_result.append('pass')
        else:
            str_result.append('fail')
    return str_result        
student_result([35, 67, 28, 90, 40, 55]) 
print(str_result)


