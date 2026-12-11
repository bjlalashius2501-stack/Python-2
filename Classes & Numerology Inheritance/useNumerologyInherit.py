"""
	Name: Brandon Lalashius
	Assignment: Classes & Numerology with Inheritence
	Submitted on: 12-11-2026
	GITHUB: https://github.com/bjlalashius2501-stack/Python-2/

	NOTE: I USED PYTHON 3.14 FOR THIS
	NOTE: I USE VSCODE BETTER COMMENTS EXTENSION. THATS WHY COMMENTS HAVE EITHER A '!', '*', OR '?'
			ALLOWS FOR THE COMMENTS TO BE COLORED

	REFLECTION:
		What I liked about the assignment was how I was able to utilize the @property decorator.

		What I struggled with was trying to figure out the proper layout for the class (without rewriting it)

		The way that decoration works is by essentially allowing a function inherit specific features and information without
			having to rewrite code over and over. It helps coders by elimintating unnecessary repetition. 
		
		Two things I learned from this assignment are:
			1. How to utilize the @property decorator in practice
			2. The proper way to layout a class for inheritance.
"""


from numerologyLifePathDetails import NumerologyLifePathDetails

def main():
	while True:		#* Just enter a name, won't quit if it's blank
		sNameBL = input("Please enter your name >> ")
		if sNameBL == None or sNameBL == '': print("Please enter a valid name!")
		elif not all(letter.isalpha() for letter in sNameBL.replace(' ', '')): print("Please enter a valid name!")
		else: break

	while True:		#* Enter your DOB, check it qualifies, then calculate
		sDOBBL = input("Please enter your Date of Birth as so: mm-dd-yyyy or mm/dd/yyy >> ")
		if sDOBBL == None or sDOBBL == '': print("Please do not leave blank!")	

		lDOBListBL = list(sDOBBL)
		listDOBBL = [i for i in lDOBListBL if i != '-' and i != '/']


		
		#* Print out alerts if there is an issue, and continue the loop
		if len(listDOBBL) != 8: print("Please have the date as mm-dd-yyyy or mm/dd/yyyy for a total of 8 numbers and 2 separators!")
		if not all(element.isdigit() for element in listDOBBL): print("Please only use whole numbers for the month, day, year!")
		if '-' not in lDOBListBL and '/' not in lDOBListBL: print("Please use either '-' or '/' as the separators!")



		#* if the DOB has 8 valid numbers and valid separators then break the loop!
		if len(listDOBBL) == 8:
			if '-' in lDOBListBL or '/' in lDOBListBL:
				if all(element.isdigit() for element in listDOBBL):
					break

	#* instantiate the Numerology class as clientNumerologyReportBL
	clientNumerologyReportBL = NumerologyLifePathDetails(sNameBL, sDOBBL)

	
	print(f"===== CLIENT DATA =====\n{clientNumerologyReportBL}")
	


#? Just making sure the main function isn't ran as an imported function instead of
#? being ran as the primary main file (such as 'main.py')
if __name__ == '__main__': main()
