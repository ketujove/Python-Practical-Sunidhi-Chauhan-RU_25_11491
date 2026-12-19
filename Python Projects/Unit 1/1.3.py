# Immutable Student Gradebook Analytics

n = int(input("Enter number of students: "))

students = []

for i in range(n):
    print("\nEnter details of Student", i + 1)

    roll_no = input("Enter Roll Number: ")
    name = input("Enter Name: ")

    marks = []

    for j in range(4):
        mark = float(input(f"Enter marks in Subject {j + 1}: "))
        marks.append(mark)

    students.append((roll_no, name, tuple(marks)))

# Convert list into nested tuple
students = tuple(students)

results = []
subject_totals = [0, 0, 0, 0]

print("\n---------- STUDENT RESULT ----------")
print(f"{'Roll No':<12}{'Name':<15}{'Total':<10}{'Percentage':<15}{'Grade'}")

for roll, name, marks in students:

    total = sum(marks)
    percentage = total / 4

    for i in range(4):
        subject_totals[i] += marks[i]

    if percentage >= 90:
        grade = 'A'
    elif percentage >= 80:
        grade = 'B'
    elif percentage >= 70:
        grade = 'C'
    elif percentage >= 40:
        grade = 'D'
    else:
        grade = 'F'

    results.append((roll, name, total, percentage, grade))

    print(f"{roll:<12}{name:<15}{total:<10.2f}{percentage:<15.2f}{grade}")

# Class topper and lowest scorer
topper = max(results, key=lambda x: x[3])
lowest = min(results, key=lambda x: x[3])

print("\n---------- CLASS ANALYSIS ----------")

print("Class Topper:", topper[1])
print("Lowest Scorer:", lowest[1])

# Subject-wise averages
print("\nSubject-wise Averages:")

for i in range(4):
    average = subject_totals[i] / n
    print(f"Subject {i + 1}: {average:.2f}")

# Students passing all subjects
passed = 0

for roll, name, marks in students:
    if all(mark >= 40 for mark in marks):
        passed += 1

print("\nStudents passing all subjects:", passed)

# Rank students by percentage
ranked_students = sorted(results, key=lambda x: x[3], reverse=True)

ranked_names = tuple(student[1] for student in ranked_students)

print("\nRanked Tuple of Student Names:")
print(ranked_names)