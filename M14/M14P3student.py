# Module 14, Problem 3

# Define the M14P2student class and its methods 
class M14P3student: 

	# Create dictionary object to store student's district code 
	district_code_dictionary = {"I": 250, "O": 500, "X": 800, "G": 250}

	# Initializer method to initialize student object to its variables 
	def __init__(self, first, last, district_code, credits):
		self.first = first
		self.last = last 
		self.district_code = district_code
		self.credits = credits 

	# Create method to calculate tuition owed 
	def calculate_tuition(self):
		
		tuition_rate = self.district_code_dictionary[self.district_code]

		return tuition_rate * self.credits

