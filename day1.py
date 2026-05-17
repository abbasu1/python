# Math = int(input("enter your Math subject marks"))
# English = int(input("enter your English subject marks"))
# Urdu = int(input("enter your Urdu subject marks"))
# programming = int(input("enter your programming subject marks"))
# operating_system = int(input("enter your operating system subject marks"))
# Database = int(input("enter your Database subject marks"))

# def Grades(sub_name, sub_marks):

#     if sub_marks >= 90:
#         print(f"{sub_name} Grade A+")

#     elif sub_marks >= 80:
#         print(f"{sub_name} Grade A")

#     elif sub_marks >= 70:
#         print(f"{sub_name} Grade B+")

#     elif sub_marks >= 60:
#         print(f"{sub_name} Grade B")

#     elif sub_marks >= 50:
#         print(f"{sub_name} Grade C")

#     elif sub_marks >= 40:
#         print(f"{sub_name} Grade D")

#     else:
#         print(f"{sub_name} Fail")


# Grades("Math", Math)
# Grades("English", English)
# Grades("Urdu", Urdu)
# Grades("Programming", programming)
# Grades("Operating System", operating_system)
# Grades("Database", Database)


# subjects = ["Math", "English", "Urdu", "Programming", "Operating System", "Database"]

# for sub in subjects:
#     marks = int(input(f"Enter {sub} marks: "))

#     if marks >= 90:
#         grade = "A+"
#     elif marks >= 80:
#         grade = "A"
#     elif marks >= 70:
#         grade = "B+"
#     elif marks >= 60:
#         grade = "B"
#     elif marks >= 50:
#         grade = "C"
#     elif marks >= 40:
#         grade = "D"
#     else:
#         grade = "Fail"

#     print(f"{sub} Grade {grade}")

# def get_grade(marks):
#     return (
#         "A+" if marks >= 90 else
#         "A"  if marks >= 80 else
#         "B+" if marks >= 70 else
#         "B"  if marks >= 60 else
#         "C"  if marks >= 50 else
#         "D"  if marks >= 40 else
#         "Fail"
#     )

# subjects = ["Math", "English", "Urdu", "Programming", "OS", "Database"]

# for sub in subjects:
#     marks = int(input(f"Enter {sub} marks: "))
#     print(f"{sub} Grade {get_grade(marks)}")


    # Simple Python class using constructor and self keyword

# class Student:
    
    # Constructor
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     # Method
#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)


# # Creating object
# s1 = Student("Ali", 20)

# # Calling method
# s1.display()
# import numpy as np

# arr = np.array([1, 2, 3, 4])

# print(arr)
# print(np.__version__)
import numpy as np
python_list = list(range(1000))
numpy_array = np.arange(1000)
print(numpy_array)

print()