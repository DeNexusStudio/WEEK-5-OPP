# Activity 1: Create a class and demonstrate inheritance & encapsulation

class Smartphone:
    # Constructor (initializer)
    def __init__(self, brand, model, storage, battery_life):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.__battery_life = battery_life  # Encapsulation (private attribute)

    # Method to display smartphone details
    def phone_info(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage."

    # Method to access battery life safely (encapsulation getter)
    def get_battery_life(self):
        return f"Battery life: {self.__battery_life} hours"

    # Method to simulate using the phone
    def use_phone(self, hours):
        self.__battery_life -= hours
        return f"Used {hours} hours, remaining battery: {self.__battery_life} hours"


# Child class (Inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery_life, cooling_system):
        super().__init__(brand, model, storage, battery_life)  # call parent constructor
        self.cooling_system = cooling_system

    # Override method (Polymorphism)
    def phone_info(self):
        return f"{self.brand} {self.model} - Gaming Edition with {self.storage}GB storage and {self.cooling_system} cooling."


# Create objects
phone1 = Smartphone("Samsung", "S23", 256, 24)
gaming_phone = GamingPhone("Asus", "ROG Phone 7", 512, 30, "Liquid Cooling")

# Test methods
print(phone1.phone_info())
print(phone1.get_battery_life())
print(phone1.use_phone(5))

print(gaming_phone.phone_info())
print(gaming_phone.get_battery_life())






# Activity 2: Polymorphism with animals/vehicles

class Vehicle:
    def move(self):
        print("This vehicle moves in some way.")

class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road!")

class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky!")

class Boat(Vehicle):
    def move(self):
        print("🚤 Sailing on water!")

# Create objects
car = Car()
plane = Plane()
boat = Boat()

# Demonstrating polymorphism
vehicles = [car, plane, boat]

for v in vehicles:
    v.move()
