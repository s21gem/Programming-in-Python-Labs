# Lab 05 - Problem 2: Bus class that inherits from Vehicle
# Topics: Inheritance, Method Overriding, super()


class Vehicle:
    def __init__(self, name, seating_capacity):
        self.name = name
        self.seating_capacity = seating_capacity

    def fare(self):
        """Base fare: seating capacity x 100."""
        return self.seating_capacity * 100


class Bus(Vehicle):
    MAINTENANCE_CHARGE = 0.10  # 10% added to the base fare

    def fare(self):
        """Bus fare: the parent's base fare plus a 10% maintenance charge."""
        base_fare = super().fare()
        return base_fare + base_fare * self.MAINTENANCE_CHARGE


if __name__ == "__main__":
    car = Vehicle("Private Car", 4)
    bus = Bus("AIUB Bus", 40)

    print(f"{'Vehicle':<12} {'Seats':<6} {'Base fare':<10} {'Final fare':<10}")
    print("-" * 42)
    for v in (car, bus):
        base = Vehicle.fare(v)
        print(f"{v.name:<12} {v.seating_capacity:<6} {base:<10.2f} {v.fare():<10.2f}")

    print(f"\nBus fare check: 40 x 100 = 4000, plus 10% = {bus.fare():.2f}")
    print("Bus is a Vehicle:", isinstance(bus, Vehicle))
