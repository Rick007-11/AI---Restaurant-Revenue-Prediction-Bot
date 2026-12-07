students = [
    ("Rahul", {"Python", "SQL"}, {"Math": 85, "Python": 90}),
    ("Priya", {"Python", "Java"}, {"Math": 92, "Python": 88}),
    ("Amit", {"SQL", "Python"}, {"Math": 78, "Python": 85})
]

# 1. Print all student names
print("Student Names: \n")
for student in students:
    print(student[0])

# 2. Print subjects studied by each student
print("\nSubjects studied:")
for student in students:
    print(student[0], ":", student[1])

# 3. Print Rahul's Python marks
for student in students:
    if student[0] == "Rahul":
        print("\nRahul's Python Marks:", student[2]["Python"])

# 4. Find all unique subjects
unique_subjects = set()
for student in students:
    unique_subjects.update(student[1])

print("\nUnique Subjects:", unique_subjects)

# 5. Calculate each student's total marks
print("\nTotal Marks:")
totals = {}

for student in students:
    total = sum(student[2].values())
    totals[student[0]] = total
    print(student[0], ":", total)

# 6. Find student with highest Python marks
highest_python = max(students, key=lambda x: x[2]["Python"])
print("\nHighest Python Marks:")
print(highest_python[0], ":", highest_python[2]["Python"])

# 7. Add Machine Learning to Rahul's subjects
for student in students:
    if student[0] == "Rahul":
        student[1].add("Machine Learning")

print("\nRahul's Updated Subjects:")
for student in students:
    if student[0] == "Rahul":
        print(student[1])

# 8. Change Amit's Math marks from 78 to 82
for student in students:
    if student[0] == "Amit":
        student[2]["Math"] = 82

print("\nAmit's Updated Marks:")
for student in students:
    if student[0] == "Amit":
        print(student[2])

# 9. Convert student names into a tuple
names_tuple = tuple(student[0] for student in students)
print("\nNames Tuple:", names_tuple)

# 10. Create dictionary: name -> total marks
total_marks_dict = {}

for student in students:
    total_marks_dict[student[0]] = sum(student[2].values())

print("\nName and Total Marks Dictionary:")
print(total_marks_dict)