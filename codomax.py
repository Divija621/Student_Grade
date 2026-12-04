
# STUDENT GRADE ANALYZER USING PYTHON

# Function to calculate grade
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


# Function to analyze student marks
def analyze_student(name, marks, register):
    total = sum(marks.values())
    average = total / len(marks)

    # Pass or Fail
    if all(mark >= 35 for mark in marks.values()):
        status = "PASS\nCongratulations! Excellent effort"
        grade = calculate_grade(average)
    else:
        status = "FAIL\nKeep practicing. Better luck next time"
        grade = "F"

    # Student report
    print("\n================================")
    print("       STUDENT REPORT")
    print("================================")

    print("Student Name:", name)
    print("Register No",register)

    print("\nSubject-wise Marks:")
    for subject, mark in marks.items():
        print(subject, ":", mark)

    print("\nTotal Marks:", total)
    print("Average Marks:", round(average, 2))
    print("Grade:", grade)
    print("Result:", status)

    print("================================")


# Main Program
print("================================")
print("   STUDENT GRADE ANALYZER")
print("================================")

students = []

while True:

    name = input("Enter Student Name: ")
    register = input("Enter Register No: ")

    marks = {}

    subjects = ["Tamil", "English", "Maths", "Science", "Computer"]

    for subject in subjects:
        while True:
            try:
                mark = int(input("\nEnter " + subject + " Mark: "))

                if 0 <= mark <= 100:
                    marks[subject] = mark
                    break
                else:
                    print("Please enter marks between 0 and 100.")

            except ValueError:
                print("Invalid input! Enter a number.")

    # Store student details
    student = {
        "name": name,
        "marks": marks
    }

    students.append(student)

    # Display report
    analyze_student(name, marks, register)

    choice = input("\nDo you want to add another student? (yes/no): ")

    if choice.lower() != "yes":
        break


# Final Summary
print("\n========== CLASS SUMMARY ==========")

for student in students:
    print("\nStudent:", student["name"])
    total = sum(student["marks"].values())
    average = total / len(student["marks"])

    if all(m >= 35 for m in student["marks"].values()):
        print("Result: PASS " )
        print("Congratulations! Excellent effort")
    else:
        print("Result: FAIL")
        print("Keep practicing. Better luck next time")

    print("Total:", total)
    print("Average:", round(average, 2))

print("\nTotal Students:", len(students))
print("Thank you for using Student Grade Analyzer!")
