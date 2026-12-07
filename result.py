
# Student Result Program

# Store students' names and marks
students = [
    ("Ali", 85),
    ("Sara", 62),
    ("Usman", 35)
]

# Function to calculate grade
def get_grade(marks):
    if marks >= 80:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 40:
        return "C"
    else:
        return "Fail"


# Loop through all students
print("STUDENT RESULTS")
print("------------------------------")

for name, marks in students:
    grade = get_grade(marks)

    print(f"{name:<10} {marks:<5} Grade: {grade}")
