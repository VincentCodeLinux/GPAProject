#This is the list of the students and their gpa's
studentlist = [
                ["Adam", 3.0],
               ["Ava", 1.5],
               ["Bob", 1.8],
               ["Stewie", 3.4],
               ["Frank", 3.2],
               ["Bill", 4.0],
               ["Paul", 1.0],
               ["Liz", 0.8],
               ["Emily", 1.1],
                ["Oscar", 3.3],
               ]
#For loop that looks at the list and determins the pass or fail
for student in studentlist:
    #Checks the name
    name = student[0]
    #Checks the gpa
    gpa = student[1]
    #Checks if the gpa is greater or less than 2.0
    if gpa >= 2.0:
        result = "Pass"
    else:
        result = "Fail"
        #Prints if the students passed or failed
    print(name, "has a gpa of", gpa, "which means they", result)

