"""Manage the food menu and its text file."""

from food import FoodItem


class Menu:
    """Look up dishes by their food IDs."""

    def __init__(self):
        """Start with an empty menu."""
        self.foods = {}
        self.filename = "menu.txt"

    def add_food(self, food):
        """Accept only a new ID and a valid food name."""
        if food.food_id <= 0 or food.food_id in self.foods:
            raise ValueError("Use a new positive ID.")
        if not food.name or "," in food.name:
            raise ValueError("Enter a food name without commas.")
        self.foods[food.food_id] = food

    def find_food(self, food_id):
        """Return the requested food or report a missing ID."""
        if food_id not in self.foods:
            raise ValueError("Food ID not found.")
        return self.foods[food_id]

    def remove_food(self, food_id):
        """Remove an existing dish."""
        if food_id not in self.foods:
            raise ValueError("Food ID not found.")
        self.foods.pop(food_id)

    def display_menu(self):
        """Show the available dishes and prices."""
        if not self.foods:
            print("The menu is empty.")
        for food in self.foods.values():
            food.display_food()

    def save_menu(self):
        """Replace the menu file after a change."""
        with open(self.filename, "w") as file:
            for food in self.foods.values():
                file.write(food.to_line())

    def load_menu(self):
        """Check saved items using the same rules as new ones."""
        with open(self.filename, "r") as file:
            for line in file:
                fields = line.strip().split(",")
                if len(fields) != 3:
                    raise ValueError("Expected ID, name and price.")
                food = FoodItem(int(fields[0]), fields[1].strip(),
                                int(fields[2]))
                self.add_food(food)
