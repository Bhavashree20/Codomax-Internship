def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"
def get_valid_marks(subject):
    while True:
        try:
            mark = int(input("Enter " + subject + " marks (0-100): "))

            if 0 <= mark <= 100:
                return mark
            else:
                print("Please enter marks between 0 and 100.")
        except ValueError:
            print("Invalid input! Please enter a number.")
def analyze_student():
    name = input("Enter student name: ")
    subjects = ["Tamil", "English", "Maths", "Science", "Social"]
    marks = {}
    for subject in subjects:
        mark = get_valid_marks(subject)
        marks[subject] = mark
    total = sum(marks.values())
    average = total / len(subjects)
    grade = calculate_grade(average)
    if any(mark < 35 for mark in marks.values()):
        result = "FAIL"
    else:
        result = "PASS"
    print("\n===== STUDENT PERFORMANCE REPORT =====")
    print("Student Name:", name)
    print("--------------------------------------")
    for subject, mark in marks.items():
        print(subject, ":", mark)
    print("--------------------------------------")
    print("Total Marks:", total, "/ 500")
    print("Average Marks:", round(average, 2))
    print("Grade:", grade)
    print("Result:", result)
    print("--------------------------------------")
analyze_student()