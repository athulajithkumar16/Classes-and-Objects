class Vehicle:
    def __init__(self, vehicle_type, model, base_rate):
        self.vehicle_type = vehicle_type
        self.model = model
        self.base_rate = base_rate


class Car(Vehicle):
    def rental_cost(self, distance):
        return self.base_rate + 15 * distance

class Bike(Vehicle):
    def rental_cost(self, distance):
        return self.base_rate + 5 * distance

class Truck(Vehicle):
    def rental_cost(self, distance):
        return self.base_rate + 25 * distance

# vehicle_type: "Car"
# model: "Toyota"
# base_rate: 500
# distance: 100