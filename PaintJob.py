#Open math library for ceil function
import math

#define main program
def main():
    #call getfloatinput for all inputs for data verification
    fWallSqFeet = getFloatInput("Enter the wall space in square feet:", .01)
    fPaintPrice = getFloatInput("Enter the paint price per gallon:", .01)
    fFeetPerGallon = getFloatInput("Enter the feet per gallon:", .01)
    fLaborPerGallon = getFloatInput("How many labor hours per gallon:", .01)
    fLaborPerHour = getFloatInput("Labor charge per hour:", .01)
    #String for State
    sState = str(input("State job is in:"))
    #String for last name
    sLastName = str(input("Customer last name is:"))

#Call other functions for calculations
    iGetPaint = getGallonsofPaint(fWallSqFeet, fFeetPerGallon)
    fLabor = getLaborHours(fLaborPerGallon, iGetPaint)
    fLaborCost = getLaborCost(fLabor, fLaborPerHour)
    fPaintCost = getPaintCost(iGetPaint, fPaintPrice)
    fState = getSalesTax(sState)
    fTax = getTaxTotal(fLaborCost, fPaintCost, fState)
    fCost = getTotalCost(fLaborCost, fPaintCost, fTax)
    fTotal = showCostEstimate(iGetPaint, fLabor, fPaintCost, fLaborCost, fTax, fCost, sLastName)

#Input and data verification function,
def getFloatInput(sPrompt, nMinNumber):
    fValue = -1
    while fValue < nMinNumber:
        try:
            fValue = float(input(sPrompt))
            if fValue < nMinNumber:
                print ("Input must be greater than or equal to: ", nMinNumber)
                continue
        except ValueError:
            print ("Input must be greater than or equal to ", nMinNumber)
        continue
    return fValue

#function to calc gallons of paint, calls cel math function to round numbers up so there isnt a shortage of paint
def getGallonsofPaint(fWallSqFeetIn, fFeetPerGallonIn):
    iGallonsOfPaint = math.ceil(fWallSqFeetIn / fFeetPerGallonIn)
    return iGallonsOfPaint
#calc labor hours
def getLaborHours(fLaborPerGallonIn, iGallonsOfPaintIn):
    return fLaborPerGallonIn * iGallonsOfPaintIn

#calc labor cost
def getLaborCost(fLaborHoursIn, fPaintLaborChargeIn):
    return fLaborHoursIn * fPaintLaborChargeIn

#calc paint cost
def getPaintCost(iGallonsIn, fPrincePerGallonIn):
    return iGallonsIn * fPrincePerGallonIn

#changes inputed string variable to a float for calculations, if none of the listed state tax is 0
def getSalesTax(sStateIn):
    fTaxRate = 0
    if sStateIn == "CT":
        fTaxRate = .06
    elif sStateIn == "MA":
        fTaxRate = .0625
    elif sStateIn == "ME":
        fTaxRate = .085
    elif sStateIn == "NH":
        fTaxRate = 0
    elif sStateIn == "RI":
        fTaxRate = .07
    elif sStateIn == "VT":
        fTaxRate = .06
    else:
        fTaxRate = 0
    return fTaxRate

#calc total tax of labor and paint
def getTaxTotal (fLaborCostin, fPaintCostIn, fTaxRateIn):
    return (fLaborCostin + fPaintCostIn) * fTaxRateIn

#get total cost adding labor, paint and tax totals
def getTotalCost (fLaborCostin, fPaintCostIn, fTaxIn):
    return(fLaborCostin + fPaintCostIn + fTaxIn)

#Produces cost estimate file for prints values to the screen
def showCostEstimate(iGetPaintIn, fLaborIn, fPaintCostIn, fLaborCostIn, fTaxIn, fCostIn, sLastNameIn):
    #sLastName for naming the file correctly with customers last name, opens and creates file
    Paint_code = open(f'{sLastNameIn}_PaintJobOutput.txt.', 'w')

    Paint_code.write(f"Gallons of paint: {iGetPaintIn:,.0f} \n")
    Paint_code.write(f"Hours of labor: {fLaborIn:,.2f} \n")
    Paint_code.write(f"Paint Charges: ${fPaintCostIn:,.2f} \n")
    Paint_code.write(f"Larbor Charges: ${fLaborCostIn:,.2f} \n")
    Paint_code.write(f"Tax: ${fTaxIn:,.2f} \n")
    Paint_code.write(f"Total Cost: ${fCostIn:,.2f} \n")
    Paint_code.close()
#prints to screen the above and name of the created file
    print(f"Gallons of paint: {iGetPaintIn:,.0f}")
    print(f"Hours of labor: {fLaborIn:,.2f}")
    print(f"Paint Charges: ${fPaintCostIn:,.2f}")
    print(f"Larbor Charges: ${fLaborCostIn:,.2f}")
    print(f"Tax: ${fTaxIn:,.2f} ")
    print(f"Total Cost: ${fCostIn:,.2f} ")
    print(f"File: {sLastNameIn}_PaintJobOutput.txt was created")
    return

#runs main as defined
main()
