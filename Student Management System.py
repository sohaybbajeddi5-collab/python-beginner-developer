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
name=input("enter your name: ")
note1=float(input("enter the first note: "))
note2=float(input("enter the second note: "))
note3=float(input("enter the third note: "))
#________________________________________________#
def student_result (name, note1, note2, note3):
    if note1 < 0 or note1 > 20 :
        return ("the first note is invalid")
    if note2 < 0 or note2 > 20 :
        return ("the second note is invalid")
    if note3 < 0 or note3 > 20 :
        return ("the third note is invalid")
    student_name = name
    average = student_average(note1,note2,note3)
    result = get_grade(average)
    status = passed_or_failed(average)
    return (f"the student name is {student_name} \n and his average is {average}\n and his result is {result} \n and his status is {status}")
print (student_result(name, note1, note2, note3))
#________________________________________________#
