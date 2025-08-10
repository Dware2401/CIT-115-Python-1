#define maine
def main():
    #intiate list
    salesValues = []
    #intiate variables
    sStop = "Y"

    #prompting entries as long as enter another value is Y
    while sStop == "Y":
            #use getFloatInput for verification assign to index in list
            salesValues.append(getFloatInput("Enter the property sales value:"))
            #turning any lower case to up and striping spaces
            sStop = input("Enter another value? (Y/N):").upper().strip()
            while sStop != "Y"  and sStop != "N":
                sStop = input("Enter another value? (Y/N):").upper().strip()
            else:
                continue
    #once N is entered, print data
    else:
        #sort list low to high
        salesValues.sort()
        #print values in list "index+1" makes for prop labeling of list items
        for index in range(len(salesValues)):
            print(f"Property {index + 1}: ${salesValues[index]:>12,.2f}")
        print(f"{'Minimum:':12} ${min(salesValues):>13,.2f}")
        print(f"{'Maximum:':12} ${max(salesValues):>13,.2f}")
        print(f"{'Total:':12} ${sum(salesValues):>13,.2f}")
        print(f"{'Average:':12} ${sum(salesValues)/len(salesValues):>13,.2f}")
        #prints value from getMedian function
        print(f"{'Median:':12} ${getMedian(salesValues):>13,.2f}")
        print(f"{'Commission:':12} ${sum(salesValues)* .03:>13,.2f}")

def getFloatInput(sPrompt):
    fValue = -1
    while fValue <=0:
        try:
            fValue = float(input(sPrompt))
            if fValue <= 0:
                print ("Input must be greater than or equal to 0.",)
                continue
        except ValueError:
            print ("Input must be greater than or equal to 0.")
        continue
    return fValue

def getMedian(salesValuesIn):
    #if even modulo will be 0 (nothing will be left after division)
    if len(salesValuesIn) % 2 == 0:
        iPostionA = int(len(salesValuesIn) / 2)
        iPostionB = int(iPostionA - 1)
        # 2 elements averaged for even
        fMedian = (salesValuesIn[iPostionA] + salesValuesIn[iPostionB]) / 2
    else:
        #one element for off
        iPostionA = len(salesValuesIn) // 2
        fMedian = salesValuesIn[iPostionA]
    return fMedian
#calls main
main()