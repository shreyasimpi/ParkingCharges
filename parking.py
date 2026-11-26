
vehicle_type = input("Enter vehicle type: ")
vehicle_number = input("Enter vehicle number: ")
hours = int(input("Enter parking duration in hours: "))

if vehicle_type == "Two-wheeler":
    rate = 20
elif vehicle_type == "Four-wheeler":
    rate = 50
elif vehicle_type == "Heavy vehicle":
    rate = 100
else:
    rate = 0

fee = rate * hours

print("\nVehicle Type:", vehicle_type)
print("Vehicle Number:", vehicle_number)
print("Parking Duration:", hours, "hours")
print("Total Parking Fee: Rs.", fee)
