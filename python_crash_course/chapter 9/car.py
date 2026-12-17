class Car:
    def __init__(self, make, model, year):
        """Initialize attributes to describe a car.""" 
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0 # Default Value

    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name.""" 
        long_name = f"{self.make} {self.model} {self.year}" 
        return long_name.title()

    def read_odometer(self):
        """Print a statement showing the car's mileage.""" 
        print(f"This car has {self.odometer_reading} miles on it.")

class ElectricCar(Car):
    def __init__(self, make, model, year):
        """Initialize attributes to the parent class"""
        super().__init__(make, model, year)
        self.battery = 56.64

    def describe_battery(self):
        print(f"This car has a battery of {56.64}-kWh battery.")


# my_new_car = Car('audi', 'a4', 2019) 
# print(my_new_car.get_descriptive_name()) 
# my_new_car.read_odometer()

# my_byd = ElectricCar('b y d', 'sealion 6', 2025)
# print(my_byd.get_descriptive_name()) 
# my_byd.describe_battery()