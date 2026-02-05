# Student Marks Analysis
# Author: Melvin Bastin
# Purpose: Hands-on Python + logic + GitHub practice

# Step 1: Store student data
students = {
    "Akhil": 78,
    "Rahul": 85,
    "Sneha": 92,
    "Anjali": 67,
    "Kiran": 74
}

# Step 2: Display all students and marks
print("Student Marks:")
for name, marks in students.items():
    print(f"{name}: {marks}")

print("-" * 30)

# Step 3: Calculate average marks
total_marks = sum(students.values())
average_marks = total_marks / len(students)

print(f"Average Marks: {average_marks:.2f}")

print("-" * 30)

# Step 4: Find topper
topper = max(students, key=students.get)
print(f"Topper: {topper} with {students[topper]} marks")

print("-" * 30)

# Step 5: Grade classification
print("Grade Classification:")
for name, marks in students.items():
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    else:
        grade = "D"

    print(f"{name}: Grade {grade}")
