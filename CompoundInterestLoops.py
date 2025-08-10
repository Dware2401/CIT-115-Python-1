#input values with input validation, Checking they are numbers and that all but goals is greater than 0
fDeposit = 0
while fDeposit <= 0:
    try:
        fDeposit = fAccountBalance = float(input("What is the original deposit (positive value):"))
        if fDeposit < 0: #less than 0 raise exception value error
            raise ValueError
    except ValueError:
        print("Input must be positive numeric value")

fInterestRate = 0
while fInterestRate <= 0:
    try:
        fInterestRate = float(input("what is the Interest Rate (positive value):"))
        if fInterestRate < 0: #less than 0 raise exception value error
            raise ValueError
    except ValueError:
        print("Input must be positive numeric value")

iMonths = 0
while iMonths <= 0:
    try:
        iMonths = iMonthstoGoal = int(input("What is the number of months (positive value):"))
        if iMonths < 0: #less than 0 raise exception value error
            raise ValueError
    except ValueError:
        print("Input must be positive numeric value")

fGoal = -1
while fGoal <= -1:
    try:
        fGoal = float(input("What is the goal amount (Can be 0 but not negative):"))
        if fGoal < 0: #less than 0 raise exception value error
            raise ValueError
    except ValueError:
        print("Input must be positive numeric value")

#Calculation to find monthly interest rate
fMonthInterestRate = (fInterestRate/100)/12

#setting account balance equal to deposit so not to change inputed data if needed for reuse
fAccountBalance = fDeposit

#calc monthly balance and outputting
for iMonthCount in range(1,iMonths+1):
    fAccountBalance += (fAccountBalance * fMonthInterestRate)
    print( f"Month {iMonthCount} Account balance is: ${fAccountBalance:,.2f}")

#if goal is 0, 0 months to reach goal
if fGoal == 0:
    iMonths = 0

#calc the number of months it take to reach goal
while fAccountBalance < fGoal:
   fAccountBalance += (fAccountBalance * fMonthInterestRate)
   iMonthstoGoal += 1

  #output number of months to reach goal
print(f"It will take {iMonthstoGoal} months to reach the goal of ${fGoal:,.2f}")