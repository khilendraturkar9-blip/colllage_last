# Section 2 — Exception Handling
#  StudentRegirationSystem
    
class  InvalidAgeError(Exception):
        pass

class InvalidMarksError(Exception):
        pass

try:
    # User input
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    marks = int(input("Enter student marks: "))

    if age < 15 or age > 30:
        raise InvalidAgeError("Invalid age! Age must be between 15 and 30")

    if marks < 0 or marks > 100:
        raise InvalidMarksError("Invalid marks! Marks must be between 0 and 100")

    print("Student registered successfully!")

except InvalidAgeError as e:
    print(e)

except InvalidMarksError as e:
    print(e)

except ValueError:
    print("Please enter valid valuse")

finally:
    print("Registration process completed.")


# Q5. Create a File Reader System: 

#  File Reader System
try:
    filename = input("Enter file name: ")

    file = open(filename, "r")

    content = file.readlines()

    if len(content) == 0:
        print("File is empty!")
    else:
        print("Total number of lines:", len(content))

    file.close()

except FileNotFoundError:
    print("File does not exist!")

finally:
    print("Operation complete!")