# Student Grade Calculator
# My First Python Project

print("================================")
print("     STUDENT GRADE CALCULATOR")
print("================================")

# Taking student information
name = input("Enter student name: ")

# Taking marks in five subjects
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]

marks = []

for subject in subjects:
    while True:
        try:
            mark = float(input(f"Enter marks in {subject}: "))

            if 0 <= mark <= 100:
                marks.append(mark)
                break
            else:
                print("Enter marks between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")

# Calculating results
total = sum(marks)
percentage = total / len(subjects)

# Checking pass or fail
if any(mark < 35 for mark in marks):
    result = "Fail"
    grade = "F"

elif percentage >= 90:
    result = "Pass"
    grade = "A+"

elif percentage >= 80:
    result = "Pass"
    grade = "A"

elif percentage >= 70:
    result = "Pass"
    grade = "B"

elif percentage >= 60:
    result = "Pass"
    grade = "C"

elif percentage >= 35:
    result = "Pass"
    grade = "D"

else:
    result = "Fail"
    grade = "F"

# Displaying results
print("\n========== RESULT ==========")
print("Student Name:", name)
print("Total Marks:", total, "/ 500")
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)
print("Result:", result)
print("============================")
