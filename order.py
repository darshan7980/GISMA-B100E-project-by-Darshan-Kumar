"""Manage one customer's food choices."""


class Order:
    """Keep the quantity for each selected food ID."""

    def __init__(self, menu):
        """Use the restaurant menu to look up selected foods."""
        self.menu = menu
        self.customer = ""
        self.items = {}

    def add_item(self, food_id, quantity):
        """Increase the quantity when the same dish is ordered again."""
        self.menu.find_food(food_id)
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        if food_id in self.items:
            self.items[food_id] += quantity
        else:
            self.items[food_id] = quantity

    def remove_item(self, food_id):
        """Remove all portions of a dish from the order."""
        if food_id not in self.items:
            raise ValueError("Item not in order.")
        self.items.pop(food_id)
        if not self.items:
            self.clear_order()

    def display_order(self):
        """Print each selected dish with its line cost."""
        if not self.items:
            print("No current order.")
            return
        print("Customer:", self.customer)
        for food_id in self.items:
            food = self.menu.find_food(food_id)
            quantity = self.items[food_id]
            cost = food.calculate_cost(quantity)
            print(food_id, food.name, "x", quantity, "=", cost, "EUR")

    def clear_order(self):
        """Prepare for the next customer."""
        self.customer = ""
        self.items = {}
