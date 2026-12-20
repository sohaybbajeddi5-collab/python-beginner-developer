def get_grade (note):
    if note >20:
        return ("it's inpossible")
    elif note >= 16:
        return ("excellent")
    elif note >= 14:
        return ("very good")
    elif note >= 10:
        return ("passed")
    elif note < 10 and note>= 0:
        return ("failed")
    elif note < 0:
        return ("it's inpossible")
#________________________________________________#
def passed_or_failed (note):
    if note >= 10 and note <= 20:
        return ("passed")
    elif note < 10 and note >= 0:
        return ("failed")
    else:
        return ("it's inpossible")
#________________________________________________#
def student_average (note1, note2, note3):
    average = (note1 + note2 + note3) / 3
    return average
#________________________________________________#
def student_result (name, note1, note2, note3):
    if note1 < 0 or note1 > 20 :
        return ("the first note is invalid")
    if note2 < 0 or note2 > 20 :
        return ("the second note is invalid")
    if note3 < 0 or note3 > 20 :
        return ("the third note is invalid")
    average = student_average(note1,note2,note3)
    result = get_grade(average)
    status = passed_or_failed(average)
    return (f"the student name is {name} \n and his average is {average}\n and his result is {result} \n and his status is {status}")
#________________________________________________#
students_number = int(input("enter the number of students: "))
students = []
grades =[]
student_serch = input("enter the name of the student you want to search for: ")
found = False
#________________________________________________#
for i in range (students_number):
    student = {}
    student["name"] = input("enter your name: ")
    student["note1"] = float(input("enter the first note: "))
    student["note2"] = float(input("enter the second note: "))
    student["note3"] = float(input("enter the third note: "))
    students.append(student)
#________________________________________________#
for student in students:
    result = student_result(student["name"], student["note1"], student["note2"], student["note3"])
    grades.append(result)
#________________________________________________#
for grade in grades:
    print(grade)
#________________________________________________#
for student in students:
    if student["name"]== student_serch:
        found = True
        print ("find it")
        average = student_average(student["note1"], student["note2"], student["note3"])
        print(student_serch)
        print(average)
if not found:
    print("not found")
