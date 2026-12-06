# Module 14, Problem 2 

# Define the M14P2student class and its methods 
class M14P2student: 

	# Initializer method to initialize student object to its variables 
	def __init__(self, first, last, district_code, credits):
		self.first = first
		self.last = last 
		self.district_code = district_code
		self.credits = credits 

	# Create method to calculate tuition owed 
	def calculate_tuition(self):
		if (self.district_code == "I"):
			tuition_rate = 250
		else:
			tuition_rate = 500

		return tuition_rate * self.credits


