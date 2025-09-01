# Base Class: Smartphone
class Smartphone:
    def __init__(self, brand, model, battery_life, price):
        # Encapsulation: making attributes private using underscore convention
        self._brand = brand
        self._model = model
        self._battery_life = battery_life  # in hours
        self._price = price

    # Getter methods (accessors)
    def get_brand(self):
        return self._brand

    def get_model(self):
        return self._model

    def get_battery_life(self):
        return self._battery_life

    def get_price(self):
        return f"KES. {self._price}"

    # Setter methods (mutators) - allow controlled modification
    def set_battery_life(self, hours):
        if hours >= 0:
            self._battery_life = hours
        else:
            print("Battery life cannot be negative!")

    def call(self, contact):
        print(f"{self._brand} {self._model} is calling {contact}...")

    def battery_status(self):
        print(f"Battery life remaining: {self._battery_life} hours")

    def phone_info(self):
        print(f"Phone: {self._brand} {self._model}\nBattery: {self._battery_life} hrs\nPrice: {self.get_price()}")


# Subclass: GamingSmartphone (inherits from Smartphone)
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, battery_life, price, cooling_system, refresh_rate):
        # Call the parent constructor
        super().__init__(brand, model, battery_life, price)
        self._cooling_system = cooling_system
        self._refresh_rate = refresh_rate  # in Hz

    # Overriding battery_status() for gaming context (Polymorphism)
    def battery_status(self):
        print(f"[Gaming Mode] Battery: {self._battery_life} hrs, Cooling: {self._cooling_system}")

    def start_game(self, game_name):
        print(f"Launching {game_name} on {self.get_brand()} {self.get_model()} "
              f"with {self._refresh_rate}Hz display and {self._cooling_system} cooling system.")

    def phone_info(self):
        super().phone_info()
        print(f"Cooling: {self._cooling_system}, Refresh Rate: {self._refresh_rate}Hz")


# Create objects
phone1 = Smartphone("Samsung", "Galaxy S23", 24, 25000)
gaming_phone = GamingSmartphone("Asus", "ROG Phone 7", 30, 1200, "Liquid Cooling", 165)

# Use methods
phone1.phone_info()
phone1.call("GILISHO")
phone1.battery_status()

print("\n--- GAMING SMARTPHONE ---")
gaming_phone.phone_info()
gaming_phone.start_game("PUBG Mobile")
gaming_phone.battery_status()

# Base class: Vehicle
class Vehicle:
    def __init__(self, name, speed):
        self._name = name
        self._speed = speed  # in km/h

    def move(self):
        # Generic move method (will be overridden)
        print(f"{self._name} is moving at {self._speed} km/h.")

# Subclasses with unique move() implementations
class Car(Vehicle):
    def move(self):
        print(f"{self._name} is driving smoothly at {self._speed} km/h 🚗.")

class Plane(Vehicle):
    def move(self):
        print(f"{self._name} is flying high at {self._speed} km/h ✈️.")

class Boat(Vehicle):
    def move(self):
        print(f"{self._name} is sailing gracefully at {self._speed} km/h ⛵.")

# Polymorphism in action
vehicles = [
    Car("Toyota Prado", 120),
    Plane("Boeing 747", 850),
    Boat("Luxury Yacht", 50)
]

for vehicle in vehicles:
    vehicle.move()