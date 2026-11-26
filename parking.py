
vehicle_type = input("Enter vehicle type (Two-wheeler/Four-wheeler/Heavy vehicle): ")
hours = int(input("Enter parking duration in hours: "))

vehicle_type = vehicle_type.lower().replace("-", " ").strip()

if vehicle_type == "two wheeler":
    rate = 20
elif vehicle_type == "four wheeler":
    rate = 50
elif vehicle_type == "heavy vehicle":
    rate = 100
else:
    print("Invalid vehicle type")
    exit()

total_fee = rate * hours

print("\n--- Parking Details ---")
print("Vehicle Type:", vehicle_type)
print("Parking Duration:", hours, "hours")
print("Total Parking Fee: Rs.", total_fee)
