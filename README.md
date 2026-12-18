# Restaurant Management System

This Python program helps staff at an Indian restaurant in Berlin manage the menu, take orders and print bills on screen.

## Features

- Add or remove dishes and change prices.
- View, edit or cancel an order.
- Calculate the total in euros and view previous bills.

## How to run

Install Python 3. No extra packages are needed.

Extract the ZIP and open a terminal in the folder containing both `main.py` and `menu.txt`. Run this command on Chromebook, Linux or macOS.
python3 main.py


On Windows, use `py main.py`.

Choose **1** to see the menu. If it looks empty or shows the wrong dishes, check that you started the program in the project folder.

## Example order

1. Choose **5** to add a dish to an order.
2. Enter `Aman` as the customer name, `10` as the food ID and `2` as the quantity.
3. Choose **8** to generate the bill. Two portions of Gulab Jamun cost **10 EUR**.
4. Choose **9** to see the saved bill or **0** to exit.

## Project files

- `main.py` runs the program.
- `food.py` stores dish details and calculates portion costs.
- `menu.py` manages the food menu.
- `order.py` tracks the customer's order.
- `bill.py` calculates and saves bills.
- `menu.txt` stores dishes and prices.
- `bills.txt` stores customer names and bill totals.
