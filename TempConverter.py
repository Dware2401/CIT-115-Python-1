print("Dan Ware's Temp Converter:")

sCalcTemp = 0

# Temp input
fTemp = float(input("Enter a temperature:"))

#Unit of Measure input
sUnit = str(input("Is the temperature in Fahrenheit (F) or Celsius (C):"))

#Verifying unit of measure input was correct
if sUnit != "F" and sUnit != "f" and sUnit != "C" and sUnit != "c":
    exit("Enter F or C")

#Converter F to C
if sUnit == "F" or sUnit == "f":
    if fTemp > 212:
        exit("Temp can not be > 212")
    fCalcTemp = (5.0 / 9) * (fTemp - 32)
    print(f"The Celcius equivalent is: {fCalcTemp: ,.1f}")

#Convert C to F
if sUnit == "C" or sUnit == "c":
    if fTemp > 100:
        exit("Temp can not be > 100")
    fCalcTemp = ((9.0 / 5.0) * fTemp) + 32
    print(f"The Fahrenheit equivalent is: {fCalcTemp: ,.1f}")