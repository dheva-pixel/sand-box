def calculate_grade(average):
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    elif average >= 50:
        return 'E'
    else:
        return 'F'

num_students = int(input("Enter number of students: "))

for i in range(1, num_students + 1):
    print(f"\nStudent {i}:")
    marks = []
    for j in range(1, 6):
        mark = float(input(f"  Enter marks for subject {j}: "))
        marks.append(mark)
    average = sum(marks) / 5
    grade = calculate_grade(average)
    print(f"  Average: {average:.2f}")
    print(f"  Grade: {grade}")