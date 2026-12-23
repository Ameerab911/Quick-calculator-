def get_student_info():
    name = input("enter student name:")

    marks = []

    for i in range(5):
        mark = float(input("Enter marks for subject:"))
        marks.append(mark)

    return name,marks

def calculate_total(marks):
    total = sum(marks)
    return total

def calculate_percentage(total):
    percentage = (total/500)*100
    return percentage
def calculate_grade(percentage):
    if percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >=60:
        return "C"
    elif percentage >=50:
        return "D"
    else:
        return "F"
    
def check_result(percentage):
    if percentage >=50:
        return"PASS"
    else:
        return"FAIL"
def main():
    name, marks = get_student_info()

    total = calculate_total(marks)
    percentage = calculate_percentage(total)
    grade = calculate_grade(percentage)
    result = check_result(percentage)
    print("\n-----STUDENT RESULT-----")
    print("Student name:",name)
    print("Total marks:",total,"/500")
    print("Percentage:",round(percentage,2),"%")
    print("Grade:",grade)
    print("Pass/Fail Status:",result)
        
main()

          
