#Interplanetary Weights

#Constants:
MERCURY=0.38
VENUS=0.91
MOON=0.165
MARS=0.38
JUPITER=2.34
SATURN=0.93
URANUS=0.92
NEPTUNE=1.12
PLUTO=0.066

#Enter Name and Weight
sName = input("Please Enter Name:")
fWeight = float(input("Please Enter Weight:"))

#Calculations for weight on the different planets
fWeightmercury = fWeight * MERCURY
fWeightvenus = fWeight * VENUS
fWeightmoon = fWeight * MOON
fWeightmars = fWeight * MARS
fWeightjupiter = fWeight * JUPITER
fWeightsaturn = fWeight * SATURN
fWeighturanus = fWeight * URANUS
fWeightnepune = fWeight * NEPTUNE
fWeightpluto = fWeight * PLUTO

#Output of name
print(sName, "Here is your weight on our Solar System's planets:")
#output of weights
print(f"{'Mercury:':15} {fWeightmercury: 10.2f}")
print(f"{'Venus:':15} {fWeightvenus: 10.2f}")
print(f"{'Moon:':15} {fWeightmoon: 10.2f}")
print(f"{'Mars:':15} {fWeightmars: 10.2f}")
print(f"{'Jupiter:':15} {fWeightjupiter: 10.2f}")
print(f"{'Saturn:':15} {fWeightsaturn: 10.2f}")
print(f"{'Uranus:':15} {fWeighturanus: 10.2f}")
print(f"{'Neptune:':15} {fWeightnepune: 10.2f}")
print(f"{'Pluto:':15} {fWeightpluto: 10.2f}")