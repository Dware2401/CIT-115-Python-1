#Input starting amount
fPV = float(input('Enter the starting principal: '))

#input intrest rate as the annual nominal
fR = float(input('Enter the annual interest rate: ')) / 100


# How many time it will compound per period
iM = int(input('How many times per year is the interest compounded?: '))

# Number of periods
iT = int(input('For how many years will the account earn interest?: '))

#Formula to find Future Value
fFV = float(fPV*(1+fR/iM)**(iM*iT))

# Output Future value 
print(f"At the end of {iT} years, you will have: ${fFV:,.2f}")