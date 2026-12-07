def student_result(name, marks):
    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)
    lowest = min(marks)

    if average >= 40:
        result = "Pass"
    else:
        result = "Fail"

    print("Student:", name)
    print("Total:", total)
    print("Average:", average)
    print("Highest:", highest)
    print("Lowest:", lowest)
    print("Result:", result)


student_result("Rahul", [80, 75, 90, 85, 70])