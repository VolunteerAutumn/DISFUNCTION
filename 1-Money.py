class Money:
    def __init__(self, amount_whole=0, amount_fractional=0):
        self.set_amount(amount_whole, amount_fractional)

    def set_amount(self, amount_whole, amount_fractional):
        if amount_whole < 0 or amount_fractional < 0:
            raise ValueError("Amount parts cannot be negative.")
        if amount_fractional >= 100:
            amount_whole += amount_fractional // 100
            amount_fractional = amount_fractional % 100
        self.amount_whole = amount_whole
        self.amount_fractional = amount_fractional

    def get_total(self):
        return self.amount_whole + self.amount_fractional / 100

    def set_from_total(self, total):
        if total < 0:
            raise ValueError("Total cannot be negative.")
        self.amount_whole = int(total)
        self.amount_fractional = round((total - self.amount_whole) * 100)

    def print_amount(self):
        print(f"Amount: {self.amount_whole}.{self.amount_fractional:02d}")

    def print_whole_amount(self):
        print(f"Whole Amount: {self.amount_whole}")

    def print_fractional_amount(self):
        print(f"Fractional Amount: {self.amount_fractional:02d}")

    def __str__(self):
        return f"{self.amount_whole}.{self.amount_fractional:02d}"


class Product(Money):
    def __init__(self, name, amount_whole=0, amount_fractional=0):
        super().__init__(amount_whole, amount_fractional)
        self.name = name

    def print_product_info(self):
        print(f"Product Name: {self.name}")
        self.print_amount()

    def reduce_price_amount(self, reduction_whole, reduction_fractional=0):
        reduction_total = reduction_whole + reduction_fractional / 100
        new_total = self.get_total() - reduction_total

        if new_total < 0:
            print("Reduction exceeds the product price. Price cannot be negative.")
            return

        self.set_from_total(new_total)

    def reduce_price_percentage(self, percentage):
        if percentage < 0 or percentage > 100:
            print("Percentage must be between 0 and 100.")
            return

        new_total = self.get_total() * (1 - percentage / 100)
        self.set_from_total(new_total)


if __name__ == "__main__":
    p = Product("Coffee", 10, 50)
    p.print_product_info()          # 10.50

    p.reduce_price_amount(2, 25)    # -2.25 -> 8.25
    p.print_product_info()

    p.reduce_price_percentage(10)   # -10%  -> 7.42 (approx)
    p.print_product_info()

    p.reduce_price_amount(100, 0)   # too much -> warning
