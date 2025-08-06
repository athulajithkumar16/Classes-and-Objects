# A base class Vehicle with attributes like make, model, and methods like start(), stop().

# Subclasses like Car, Truck, Motorcycle that override or extend functionality.


class Vehicle():
    def __init__(self, make, model):
        self.make = make
        self.model = model

        # print(make)
        # print(model)

    def start(self):
        print(f'{self.make} of {self.model} is starting...')

    def stop(self):
        print(f'{self.make} of {self.model} is stopping...')

class Car(Vehicle):
    def __init__(self, make, model):
        super().__init__(make, model)
    def start(self):
        print(f'{self.make} car of {self.model} is starting...')
    def stop(self):
        print(f'{self.make} car of {self.model} is stopping...')

class Truck(Vehicle):
    def __init__(self, make, model):
        super().__init__(make, model)
    def start(self):
        print(f'{self.make} truck of {self.model} is starting...')
    def stop(self):
        print(f'{self.make} truck of {self.model} is stopping...')

class Bike(Vehicle):
    def __init__(self, make, model):
        super().__init__(make, model)
    def start(self):
        print(f'{self.make} bike of {self.model} is starting...')
    def stop(self):
        print(f'{self.make} bike of {self.model} is stopping...')