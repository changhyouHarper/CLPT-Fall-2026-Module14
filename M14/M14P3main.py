# Module 14, Problem 3 (main)
# Create the Student object, test its methods 

# Import the M14P3student class 
from M14P3student import M14P3student

# Create 4 student objects 
student_1 = M14P3student('Charlie', 'You', 'I', 16) 
student_2 = M14P3student('Joe', 'Mamah', 'O', 16) 
student_3 = M14P3student('Smith', 'John', 'X', 16) 
student_4 = M14P3student('Caspian', 'Pike', 'G', 16) 

# Display Student object 1 information back to user 
# print("Student: ", student_1.first, student_1.last) seems to print an extra space
# Using print(f ...) instead 
print(f"\nStudent: {student_1.first} {student_1.last}")
print(f"District Code: {student_1.district_code}")
print(f"Enrolled Credits: {student_1.credits}")
print(f"Tuition Owed: ${student_1.calculate_tuition():.2f}")

# Display Studnet object 2 information back to user 
print(f"\nStudent: {student_2.first} {student_2.last}")
print(f"District Code: {student_2.district_code}")
print(f"Enrolled Credits: {student_2.credits}")
print(f"Tuition Owed: ${student_2.calculate_tuition():.2f}")

# Display Student object 3 information back to user 
# print("Student: ", student_1.first, student_1.last) seems to print an extra space
# Using print(f ...) instead 
print(f"\nStudent: {student_3.first} {student_3.last}")
print(f"District Code: {student_3.district_code}")
print(f"Enrolled Credits: {student_3.credits}")
print(f"Tuition Owed: ${student_3.calculate_tuition():.2f}")

# Display Studnet object 4 information back to user 
print(f"\nStudent: {student_4.first} {student_4.last}")
print(f"District Code: {student_4.district_code}")
print(f"Enrolled Credits: {student_4.credits}")
print(f"Tuition Owed: ${student_4.calculate_tuition():.2f}\n")