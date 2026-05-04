weight = float(input("Enter yout weight"))
unit = input("Enter unit (Kg/Lbs)")

if(unit == "Kg"):
    ConvertedWeight = weight*2.2
elif(unit == "Lbs"):    
     ConvertedWeight = weight*0.454
print(ConvertedWeight)