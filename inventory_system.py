import json
from datetime import datetime

# Global variable
stock_data = {}


def add_item(item="default", qty=0, logs=None):
    """Adds a given quantity of an item to the inventory."""
    if logs is None:
        logs = []

    if not isinstance(item, str) or not item:
        print("Error: Item name must be a non-empty string")
        return

    if not isinstance(qty, int) or qty < 0:
        print("Error: Quantity must be a non-negative integer")
        return

    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")


def remove_item(item, qty):
    """Removes a given quantity of an item from the inventory."""
    if item not in stock_data:
        print(f"Warning: '{item}' does not exist in inventory.")
        return

    if not isinstance(qty, int) or qty <= 0:
        print("Error: Quantity to remove must be a positive integer.")
        return

    stock_data[item] -= qty
    if stock_data[item] <= 0:
        del stock_data[item]


def get_qty(item):
    """Returns the quantity of a specific item."""
    return stock_data.get(item, 0)


def load_data(file="inventory.json"):
    """Loads inventory data from a JSON file."""
    global stock_data
    try:
        with open(file, "r", encoding="utf-8") as f:
            stock_data = json.load(f)
    except FileNotFoundError:
        print("Warning: No previous inventory file found.")
    except json.JSONDecodeError:
        print("Error: Inventory file is corrupted.")


def save_data(file="inventory.json"):
    """Saves inventory data to a JSON file."""
    try:
        with open(file, "w", encoding="utf-8") as f:
            json.dump(stock_data, f, indent=4)
    except IOError:
        print("Error: Unable to save inventory data.")


def print_data():
    """Prints a report of current inventory."""
    print("Items Report")
    if not stock_data:
        print("(Inventory is empty)")
    for item, qty in stock_data.items():
        print(f"{item} -> {qty}")


def check_low_items(threshold=5):
    """Returns a list of items with stock below threshold."""
    return [item for item, qty in stock_data.items() if qty < threshold]


def main():
    add_item("apple", 10)
    add_item("banana", 2)
    add_item(123, "ten")  # Invalid case handled
    remove_item("apple", 3)
    remove_item("orange", 1)
    print("Apple stock:", get_qty("apple"))
    print("Low items:", check_low_items())
    save_data()
    load_data()
    print_data()


if __name__ == "__main__":
    main()
