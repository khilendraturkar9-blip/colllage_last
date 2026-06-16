# Section 4 — File Handling and JSON 
# Q8. File Handling — Employee System:
import os

filename = "employees.txt"

# Create file and write 5 employees
with open(filename, "w") as file:
    file.write("Rahul - 50000\n")
    file.write("Amit - 45000\n")
    file.write("Priya - 60000\n")
    file.write("Neha - 55000\n")
    file.write("Karan - 40000\n")


# Read and print file
print("Employee Details:")
with open(filename, "r") as file:
    print(file.read())


# Append 2 more employees
with open(filename, "a") as file:
    file.write("Riya - 65000\n")
    file.write("Vijay - 70000\n")


# Read updated file
print("Updated Employee Details:")
with open(filename, "r") as file:
    print(file.read())


# Check if file exists
if os.path.exists(filename):
    print("File exists")


# Delete file
os.remove(filename)

print("File deleted successfully")

# Q9. JSON — Student Database:
import json

# Create student data
students = [
    {
        "name": "Rahul",
        "age": 20,
        "city": "Bhopal",
        "course": "Python",
        "marks": 85
    },
    {
        "name": "Amit",
        "age": 21,
        "city": "Delhi",
        "course": "Java",
        "marks": 65
    },
    {
        "name": "Priya",
        "age": 19,
        "city": "Mumbai",
        "course": "Data Science",
        "marks": 90
    },
    {
        "name": "Neha",
        "age": 22,
        "city": "Pune",
        "course": "AI",
        "marks": 55
    }
]


# Save data to JSON file
with open("students.json", "w") as file:
    json.dump(students, file, indent=4)


# Read JSON file
with open("students.json", "r") as file:
    data = json.load(file)


# Print students with marks > 70
print("Students with marks > 70:")

for student in data:
    if student["marks"] > 70:
        print(student["name"], "-", student["marks"])


# Print total number of students
print("Total number of students:", len(data))