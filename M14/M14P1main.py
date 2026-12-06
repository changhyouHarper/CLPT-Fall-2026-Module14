# Module 14, Problem 1 (main)
# Create employee objects, test M14P1employee class methods 

# Import the M14P1employee class 
from M14P1employee import M14P1employee

# Create two employee objects with their variables 
emp_1 = M14P1employee('Corey', 'Schafer', 50000)
emp_2 = M14P1employee('Test', 'User', 60000)

# Display each employee's email address 
print(f"\n{emp_1.email}")
print(f"{emp_2.email}\n")

# Display each employee's full name 
print(f"{emp_1.full_name()}")
print(f"{emp_2.full_name()}\n")

# Calculate each employee's bonus using their respective bonus rate 
# Store in respective variables 
bonus_1 = emp_1.calculate_bonus(0.10)
bonus_2 = emp_2.calculate_bonus(0.15)

# Display employee's calculated bonus 
print(f"${bonus_1:,.2f}")
print(f"${bonus_2:,.2f}\n")
