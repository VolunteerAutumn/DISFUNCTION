class Flat:
    def __init__(self, address, price, area):
        self.address = address
        self.price = price
        self.area = area

    def __eq__(self, other):
        if not isinstance(other, Flat):
            return NotImplemented
        return self.area == other.area

    def __ne__(self, other):
        if not isinstance(other, Flat):
            return NotImplemented
        return self.area != other.area

    def __lt__(self, other):
        if isinstance(other, Flat):
            return self.price < other.price
        return NotImplemented
    def __le__(self, other):
        if isinstance(other, Flat):
            return self.price <= other.price
        return NotImplemented
    def __gt__(self, other):
        if isinstance(other, Flat):
            return self.price > other.price
        return NotImplemented
    def __ge__(self, other):
        if isinstance(other, Flat):
            return self.price >= other.price
        return NotImplemented


# demo
if __name__ == "__main__":
    flat1 = Flat("123 Main St", 200000, 1000)
    flat2 = Flat("456 Elm St", 250000, 1200)
    flat3 = Flat("789 Oak St", 200000, 1000)

    print(flat1 == flat2)  # False
    print(flat1 == flat3)  # True
    print(flat1 != flat2)  # True
    print(flat1 < flat2)   # True
    print(flat1 <= flat3)  # True
    print(flat1 > flat2)   # False
    print(flat1 >= flat3)  # True
