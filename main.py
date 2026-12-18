"""Run the restaurant counter in Berlin."""

from bill import Bill
from food import FoodItem
from menu import Menu
from order import Order


def main():
    """Handle one customer at a time."""
    print("Namaste! Welcome to our Indian restaurant in Berlin.")
    menu = Menu()
    try:
        menu.load_menu()
    except FileNotFoundError:
        print("Menu file missing. Starting with an empty menu.")
    except ValueError as error:
        print("Invalid menu. File unchanged.", error)
        return
    except OSError:
        print("Cannot open menu.")
        return

    # One order is reused after each bill or cancellation.
    order = Order(menu)
    bill = Bill(order)
    while True:
        print("\n========= RESTAURANT MANAGEMENT SYSTEM =========")
        print(" 1. Display food menu")
        print(" 2. Add a new dish to the menu")
        print(" 3. Remove a dish from the menu")
        print(" 4. Update the price of a dish")
        print(" 5. Add a dish to the current order")
        print(" 6. View current order")
        print(" 7. Remove a dish from the order")
        print(" 8. Generate bill")
        print(" 9. View previous bills")
        print("10. Cancel current order")
        print(" 0. Exit")
        print("================================================")
        choice = input("Choice: ").strip()
        try:
            # Keep prices fixed while a customer is ordering.
            if order.items and choice in ("2", "3", "4", "0"):
                print("Generate the bill or cancel the order first.")
                continue
            elif choice == "1":
                print("\n================== FOOD MENU ===================")
                print("ID   Dish or drink                     Price")
                print("------------------------------------------------")
                menu.display_menu()
                print("------------------------------------------------")
            elif choice == "2":
                food_id = int(input("Food ID: "))
                name = input("Food name: ").strip()
                price = int(input("Price in EUR: "))
                menu.add_food(FoodItem(food_id, name, price))
            elif choice == "3":
                menu.remove_food(int(input("Food ID: ")))
            elif choice == "4":
                food = menu.find_food(int(input("Food ID: ")))
                food.update_price(int(input("New price in EUR: ")))
            elif choice == "5":
                if not order.items:
                    order.customer = input("Customer name: ").strip()
                    if not order.customer or "," in order.customer:
                        print("Enter a name without commas.")
                        continue
                food_id = int(input("Food ID: "))
                quantity = int(input("Quantity: "))
                order.add_item(food_id, quantity)
            elif choice == "6":
                order.display_order()
            elif choice == "7":
                order.remove_item(int(input("Food ID: ")))
            elif choice == "8":
                if not order.items:
                    print("No items to bill.")
                    continue
                bill.calculate_total()
                bill.save_bill()
                bill.display_bill()
                order.clear_order()
            elif choice == "9":
                bill.view_bills()
            elif choice == "10":
                order.clear_order()
                print("Order cancelled.")
            elif choice == "0":
                break
            else:
                print("Invalid choice.")

            if choice in ("2", "3", "4"):
                menu.save_menu()
                print("Menu saved.")
        except ValueError as error:
            print("Check your input:", error)
        except OSError:
            print("File error. Check file access.")
            if choice in ("2", "3", "4"):
                print("Menu save failed. Check menu.txt before restarting.")
                return


if __name__ == "__main__":
    main()
