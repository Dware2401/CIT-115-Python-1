#Intialize Variables
iTest1 = 0
iTest2 = 0
iTest3 = 0
iTest4 = 0
iTestAmount = 4
fAverage = 0
iLowestGrade = 0

#Input Name
sName = str(input("Name of person we are calculating the grade for:"))

#Input Test SCores
iTest1 = int(input("Test 1:"))
iTest2 = int(input("Test 2:"))
iTest3 = int(input("Test 3:"))
iTest4 = int(input("Test 4:"))

#Input dropping of lowest grade
sDrop = str(input("Do you wish to Drop the Lowest Grade Y or N?:"))

#verify no negative test scores
if iTest1 < 0 or iTest2 < 0 or iTest3 < 0 or iTest4 < 0:
    print("Test Scores must be greater than 0")
    exit(1)

#verify Y or N was entered
if sDrop != "Y" and sDrop != "N":
    print("Enter Y or N to Drop the Lowest Grade. Enter Y or N to Drop the Lowest Grade.")
    exit(1)

#when dropping lowest grade, compare test scores to find lowest and set iTestAmount to 3
if sDrop == "Y":
    iTestAmount = 3
    if iTest1 <= iTest2 and iTest1 <= iTest3 and iTest1 <= iTest4:
        iLowestGrade = iTest1
    elif iTest2 <= iTest3 and iTest2 <= iTest4:
        iLowestGrade = iTest2
    elif iTest3 <= iTest4:
        iLowestGrade = iTest3
    else:
        iLowestGrade = iTest4


#Calculate average
# If not dropping the lowest grade iLowestGrade set to 0 and iTestAmount is set to 4 per variable initialization
# If dropping lowest grade is subtracted cancelling it out and iTestAmount is set to 3 in line 33
fAverage = float((iTest1 + iTest2 + iTest3 + iTest4 - iLowestGrade)/ iTestAmount)

#compare fAverage against letter grade table to find the letter grade
if fAverage >= 97.0:
    sLetterGrade = str("A+")
elif fAverage >= 94.0:
    sLetterGrade = str("A")
elif fAverage >= 90.0:
    sLetterGrade = str("A-")
elif fAverage >= 87.0:
    sLetterGrade = str("B+")
elif fAverage >= 84.0:
    sLetterGrade = str("B")
elif fAverage >= 80.0:
    sLetterGrade = str("B-")
elif fAverage >= 77.0:
    sLetterGrade = str("C+")
elif fAverage >= 74.0:
    sLetterGrade = str("C")
elif fAverage >= 70.0:
    sLetterGrade = str("C-")
elif fAverage >= 67.0:
    sLetterGrade = str("D+")
elif fAverage >= 64.0:
    sLetterGrade = str("D")
elif fAverage >= 60.0:
    sLetterGrade = str("D-")
else:
    sLetterGrade = str("F")


#output, name, average, and letter grade
print(f"{sName}'s test average is: {fAverage: .1f}")
print(f"Letter Grade for the test is: {sLetterGrade}")
