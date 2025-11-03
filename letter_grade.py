# Program to calculate letter grades for students

num_students = int(input("Enter number of students: "))

for i in range(num_students):
    print("Enter marks for student", i+1)
    total = 0
    for j in range(5):
        marks = int(input("  Subject " + str(j+1) + " marks: "))
        total = total + marks
    average = total / 5

    if average >= 90:
        grade = 'A'
    elif average >= 80:
        grade = 'B'
    elif average >= 70:
        grade = 'C'
    elif average >= 60:
        grade = 'D'
    else:
        grade = 'F'

    print("Student", i+1, "average:", average, "Grade:", grade)
    print()