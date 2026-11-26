class Airplane:
    def __init__(self, type, model, company, capacity, passengercount=0):
        if passengercount > capacity:
            raise ValueError("Passenger count cannot exceed capacity.")
        self.type = type
        self.model = model
        self.company = company
        self.capacity = capacity
        self.passengercount = passengercount

    def __str__(self):
        return (f"Airplane Type: {self.type}, Model: {self.model}, "
                f"Company: {self.company}, Capacity: {self.capacity}, "
                f"Passengers: {self.passengercount}")

    # ==
    def __eq__(self, other):
        if not isinstance(other, Airplane):
            return NotImplemented
        return self.type == other.type

    def _change_passengers(self, delta):
            new_count = self.passengercount + delta
            if new_count < 0:
                raise ValueError("Passenger count cannot be negative.")
            if new_count > self.capacity:
                raise ValueError("Passenger count cannot exceed capacity.")
            self.passengercount = new_count

    # + - += -=
    def __add__(self, value):
        self._change_passengers(value)
        return self
    def __sub__(self, value):
        self._change_passengers(-value)
        return self
    def __iadd__(self, value):
        self._change_passengers(value)
        return self
    def __isub__(self, value):
        self._change_passengers(-value)
        return self

    # < > <= >=
    def __lt__(self, other):
        return self.capacity < other.capacity
    def __gt__(self, other):
        return self.capacity > other.capacity
    def __le__(self, other):
        return self.capacity <= other.capacity
    def __ge__(self, other):
        return self.capacity >= other.capacity


if __name__ == "__main__":
    boeing = Airplane("Passenger", "Boeing 737", "SkyLines", 180, 120)
    airbus = Airplane("Passenger", "Airbus A320", "BlueAir", 186, 150)

    print(boeing)
    print(airbus)

    boeing += 25
    print("After adding passengers:", boeing.passengercount)   # 145

    boeing -= 10
    print("After removing passengers:", boeing.passengercount) # 135

    print("Same type:", boeing == airbus)                      # True
    print("Boeing has lower capacity:", boeing < airbus)       # True
