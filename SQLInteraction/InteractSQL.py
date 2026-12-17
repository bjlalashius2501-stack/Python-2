"""
Name: Brandon Lalashius
Assignment: SQL Interaction with Python
Turned in: 12-16-2026
Github: https://github.com/bjlalashius2501-stack/Python-2
Reflection:
	What I liked was how I got to use SQL statements for creating and interacting with a database! 

	What I struggled with was joining the tables and preventing unwated duplication.

	DDL & DML statements work by allowing for the db manager to create the various tables and 
		insert the data. DML allows for joining of tables and selection of data for display. You use DDL & DML
		statements by declaring the SQL statement as a string and execute it via .execute(str).

	The SQL SELECT JOINS statement works in my code by taking the data from the three tables and 
		mixing them into one whole table. Then I can manipulate it as I need.

	Two things I learned were:
		1. SQLite3, a new (for me) library for SQL data manipulation. I've used Alembic + SQLAlchemy instead.
		2. Combining CSV reading with SQL for data transfer from txt / csv files into SQL.

	NOTE: I've used SQL before, via PostGreSQL and using PGAdmin as the access terminal.
	NOTE: The below command is the mess of disgusting I've done before
			SELECT
				u.id,
				u.username,
				u.display_name,
				u.clearance_level,
				u.active,
				ARRAY_AGG(sc.special_clearances)
					FILTER (WHERE sc.special_clearances IS NOT NULL)
					AS special_clearances
			FROM users AS u
			LEFT JOIN special_clearances AS sc
				ON u.id = sc.user_id
			GROUP BY
				u.id,
				u.username,
				u.display_name,
				u.clearance_level,
				u.active
			ORDER BY u.id;
"""
import sqlite3
from csv import DictReader	#* This makes loading from the 3 .txt files easier

#* Just create the tables, then populate
#! DON'T FORGET TO JOIN THE TABLES !#
def createAndPopulateTables(dbConn):

	#! SETTING EmployeeId TO UNIQUE IN THE Employee TABLE ONLY PREVENTS ISSUES
	dbConn.execute("CREATE TABLE IF NOT EXISTS Employee(EmployeeId INTEGER UNIQUE, Name TEXT)")
	dbConn.execute("CREATE TABLE IF NOT EXISTS Pay(EmployeeID INTEGER, Year TEXT, Earnings REAL)")
	dbConn.execute("CREATE TABLE IF NOT EXISTS SocialSecurityMinimum(Year INTEGER UNIQUE, Minimum REAL)")


	#* Load the txt file
	#* Iterate through it row by row
	#* Insert each row (using csv to ignore headers) into the database table!
	with open ('Employee.txt', 'r', encoding='utf-8') as EmployeeFile:
		csvReader = DictReader(EmployeeFile)
		for row in csvReader:
			dbConn.execute(f"INSERT OR IGNORE INTO Employee(EmployeeId, Name) \
							VALUES ('{row['EmployeeID']}', '{row['Name']}')")

	with open ('Pay.txt', 'r', encoding='utf-8') as PayFile:
		csvReader = DictReader(PayFile)
		for row in csvReader:
			dbConn.execute(f"INSERT OR IGNORE INTO Pay(EmployeeId, Year, Earnings) \
							VALUES ('{row['EmployeeID']}', '{row['Year']}', '{row['Earnings']}')")

	
	with open ('SocialSecurityMinimum.txt', 'r', encoding='utf-8') as SSfile:
		csvReader = DictReader(SSfile)
		for row in csvReader:
			dbConn.execute(f"INSERT OR IGNORE INTO SocialSecurityMinimum(Year, Minimum) \
							VALUES ('{row['Year']}', '{row['Minimum']}')")

	#! This sucks, but it works
	joinStatement = "CREATE TABLE IF NOT EXISTS CombinedData AS\
					SELECT e.Name, s.Year, p.Earnings, s.Minimum FROM Employee as e\
					INNER JOIN Pay p ON e.EmployeeId = p.EmployeeID\
					INNER JOIN SocialSecurityMinimum s ON p.Year = s.Year"

	dbConn.execute(joinStatement)
	dbConn.commit()	#! YOU MUSTN'T NOT FORGET TO COMMIT AT THE END!


#? Just a little output function, makes things easier on me
def outputData(dbCursor):
	print(f"{'EMPLOYEE NAME':<30} {'YEAR':<30} {'EARNINGS':<30}	{'MINIMUM':<30}	{'INCLUDE':<30}")

	dbCursor.execute("SELECT Name, Earnings, Year, Minimum FROM CombinedData")

	for name, earnings, year, minimum in dbCursor.fetchall():
		include = "YES" if earnings >= minimum else "NO"
		print(f"{name:<30} {year:<30} {earnings:<30,.2f} {minimum:<30,.2f} {include:<30}")



def main():
	dbConn = sqlite3.connect("EmployeeInformation.db")
	dbCursor = dbConn.cursor()
	
	createAndPopulateTables(dbConn)
	outputData(dbCursor)


if __name__ == '__main__': main()
