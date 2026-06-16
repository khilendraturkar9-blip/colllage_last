# Data Structures
# Q6. List & Tuple Operations:
# • Create a list of 8 city names
list = ["delhi","mumbai","bhopal","indore","pune","kolkata","chandighad"]

# • Print first 4 cities
print(list[0:3])

# • Print last 4 cities
print(list[-4:])

# • Add a new city at end
list.append("Hyderabad")
print(list)

# • Remove the first city
list.pop(0)
print(list)


# • Convert list to tuple and print
city_tuple = tuple(list)

print("Tuple:")
print(city_tuple)

# Q7. Set & Dictionary Operations:
# Create set of 6 students with 2 duplicates
students ={"ketan","Amit","abhishek","aary","anuj","aadrsh"
}

# Print set (duplicates removed automatically)
print("Student Set:")
print(students)

# Add 2 new students
students.add("Aajay")
students.add("devanshu")

print(students)


# Create dictionary of 4 students with marks
student_marks = {"Rahul": 85,"Amit": 65,
                "aary": 45,"ketan": 75
}


# Loop through dictionary
print("\nResult:")

for name, marks in student_marks.items():

    if marks >= 75:
        print(name, ":", marks, "- Distinction")

    elif marks >= 60:
        print(name, ":", marks, "- Pass")

    else:
        print(name, ":", marks, "- Fail")