# Smartphone Class Example 🏗️

class Smartphone:
    def __init__(self, brand, model, battery_life):
        self.brand = brand
        self.model = model
        self.battery_life = battery_life  # in hours

    def make_call(self, number):
        print(f"📞 Calling {number} from {self.model}...")

    def charge(self, hours):
        self.battery_life += hours
        print(f"🔋 Charged for {hours} hours. Battery life is now {self.battery_life} hours.")

    def __str__(self):
        return f"{self.brand} {self.model} - Battery: {self.battery_life} hrs"


# Inheritance Example
class Smartwatch(Smartphone):  # Smartwatch inherits from Smartphone
    def __init__(self, brand, model, battery_life, heart_rate_monitor):
        super().__init__(brand, model, battery_life)
        self.heart_rate_monitor = heart_rate_monitor

    def track_heart_rate(self):
        print("❤️ Tracking heart rate...")

    # Polymorphism (same method name, different behavior)
    def charge(self, hours):
        self.battery_life += hours * 0.5  # slower charging
        print(f"⌚ Smartwatch charged slowly. Battery life: {self.battery_life} hours.")


# Testing Objects
phone = Smartphone("Samsung", "Galaxy S25", 24)
watch = Smartwatch("Apple", "Watch Series 10", 18, True)

print(phone)
phone.make_call("090-123-4567")
phone.charge(3)

print(watch)
watch.track_heart_rate()
watch.charge(3)




# Polymorphism Example 🎭

class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement move()")

class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road...")

class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky...")

class Boat(Vehicle):
    def move(self):
        print("🚤 Sailing on water...")

# Test the polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()   # Each one prints differently
