# Module 14, Problem 2 (main)
# Create the Student objects, test methods 

# Import the M14P2student class 
from M14P2student import M14P2student

# Create two Student objects 
student_1 = M14P2student('Charlie', 'You', 'I', 16)
student_2 = M14P2student('Joe', 'Mamah', 'O', 16)

# Display Student object 1 information back to user 
# print("Student: ", student_1.first, student_1.last) seems to print an extra space
# Using print(f ...) instead 
print(f"\nStudent: {student_1.first} {student_1.last}")
print(f"District Code: {student_1.district_code}")
print(f"Enrolled Credits: {student_1.credits}")
print(f"Tuition Owed: ${student_1.calculate_tuition():.2f}")

# Create a space between both outputs 
print()

# Display Studnet object 2 information back to user 
print(f"Student: {student_2.first} {student_2.last}")
print(f"District Code: {student_2.district_code}")
print(f"Enrolled Credits: {student_2.credits}")
print(f"Tuition Owed: ${student_2.calculate_tuition():.2f}\n")
