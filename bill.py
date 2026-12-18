"""Calculate bills and keep a history of totals."""


class Bill:
    """Use the current order to produce a bill."""

    def __init__(self, order):
        """Set up the bill for the current order."""
        self.order = order
        self.total = 0
        self.filename = "bills.txt"

    def calculate_total(self):
        """Add the costs of all the selected dishes."""
        self.total = 0
        for food_id in self.order.items:
            food = self.order.menu.find_food(food_id)
            quantity = self.order.items[food_id]
            self.total += food.calculate_cost(quantity)

    def display_bill(self):
        """Show the final bill at the counter."""
        print("Restaurant Management System | Berlin")
        self.order.display_order()
        print("Total:", self.total, "EUR")
        print("Thank you for visiting!")

    def save_bill(self):
        """Add the name and total to the history."""
        with open(self.filename, "a") as file:
            file.write(f"{self.order.customer},{self.total}\n")

    def view_bills(self):
        """Show saved names and totals in file order."""
        try:
            with open(self.filename, "r") as file:
                records = file.readlines()
            if not records:
                print("No previous bills.")
            for line in records:
                fields = line.strip().split(",")
                if len(fields) != 2 or not fields[0] or int(fields[1]) <= 0:
                    raise ValueError("Invalid bill record.")
                print(fields[0], fields[1], "EUR")
        except FileNotFoundError:
            print("No previous bills.")
