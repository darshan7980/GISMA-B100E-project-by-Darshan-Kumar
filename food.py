"""Store the details of one food item."""


class FoodItem:
    """Represent a dish or drink priced in whole euros."""

    def __init__(self, food_id, name, price):
        """Set the ID, name and starting price."""
        self.food_id = food_id
        self.name = name
        self.update_price(price)

    def display_food(self):
        """Print one menu entry."""
        number = str(self.food_id)
        price = str(self.price)
        # Keep the prices aligned for dishes with different name lengths.
        gap = " " * max(1, 36 - len(self.name) - len(price))
        space = " " * max(1, 5 - len(number))
        print(number + space + self.name + gap + price + " EUR")

    def update_price(self, price):
        """Check the price before changing it."""
        if price <= 0:
            raise ValueError("Price must be positive.")
        self.price = price

    def calculate_cost(self, quantity):
        """Return the cost of several portions."""
        return self.price * quantity

    def to_line(self):
        """Prepare one record for the menu file."""
        return f"{self.food_id},{self.name},{self.price}\n"
