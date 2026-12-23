# Student Marks Analyzer
# Beginner Data Science Project

students = {
    "Aarav": 85,
    "Priya": 92,
    "Rahul": 67,
    "Sneha": 78,
    "Riya": 95
}

print("===== STUDENT MARKS ANALYZER =====")

total = 0

for name, marks in students.items():
    total += marks

    if marks >= 40:
        result = "Pass"
    else:
        result = "Fail"

    print(name, ":", marks, "-", result)

average = total / len(students)

topper = max(students, key=students.get)

print("\nTotal Students:", len(students))
print("Average Marks:", average)
print("Topper:", topper)
print("Highest Marks:", students[topper])

print("\n===== Analysis Completed =====")