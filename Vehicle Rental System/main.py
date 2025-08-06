from vehicles import Car, Bike, Truck

vehicle_type = input("Enter vehicle type: ").capitalize()
model = input("Enter vehicle model: ")
base_rate = float(input("Enter base rate: "))
distance = float(input("Enter distance in km: "))

if vehicle_type == "Car":
    vehicle = Car(vehicle_type, model, base_rate)
elif vehicle_type == "Bike":
    vehicle = Bike(vehicle_type, model, base_rate)
elif vehicle_type == "Truck":
    vehicle = Truck(vehicle_type, model, base_rate)
else:
    print("Invalid vehicle type")

rent = vehicle.rental_cost(distance)

print(rent)