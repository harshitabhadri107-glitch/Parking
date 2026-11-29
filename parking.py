vehicle=int(input("enter the type of vehicle:"))
hours=int(input("enter the parking hours:"))
number=int(input("enter the numvber of the vehicle:"))
print("thanks for the informatiom")
if vehicle == 2:
    fee= hours*20
elif vehicle == 4:
    fee= hours*50
elif vehicle == 6:
    fee= hours*100
else:
    fee=0
    print("invalid vehicle type")

print("vehicle type:",vehicle)
print("parking hours:",hours)
print("parking fee:",fee)
print("vehicle number:",number)