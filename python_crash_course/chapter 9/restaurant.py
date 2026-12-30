class Restaurant:
    """Simple model of a restaurant."""

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_name = cuisine_type

    def describe_restaurant(self):
        print(f"{self.restaurant_name.title()} serves {self.cuisine_name}")

    def open_restaurant(self):
        print(f"{self.restaurant_name.title()} is open")

class IceCreamStand(Restaurant):

    def __init__(self, restaurant_name, cuisine_type, flavors):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = flavors

    def show_all_flavors(self):
        print(f"Flavors: " + ", ".join(self.flavors))

restaurant = Restaurant("The brigs", "American")

restaurant.describe_restaurant()
restaurant.open_restaurant()

flavors = ['Cotton Candy', 'Mississippi Mud', 'Alphonso', 'Honey Nut Crunch']
ice_cream_stand = IceCreamStand("Buskin Robins", "American", flavors)

ice_cream_stand.describe_restaurant()
ice_cream_stand.show_all_flavors()