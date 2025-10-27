"""
Inventory system module for managing items, stock levels, and reports.
"""

import json
from datetime import datetime


class InventorySystem:
    """Class to manage inventory items, stock, and reports."""

    def __init__(self):
        """Initialize empty inventory and logs."""
        self.stock_data = {}
        self.logs = []

    def add_item(self, item="default", qty=0):
        """Add a quantity of an item to inventory.

        Args:
            item (str): Name of the item (must be non-empty string)
            qty (int): Quantity to add (must be non-negative)
        """
        if not isinstance(item, str) or not item:
            print("Error: Item name must be a non-empty string")
            return

        if not isinstance(qty, int) or qty < 0:
            print("Error: Quantity must be a non-negative integer")
            return

        self.stock_data[item] = self.stock_data.get(item, 0) + qty
        self.logs.append(f"{datetime.now()}: Added {qty} of {item}")

    def remove_item(self, item, qty):
        """Remove a quantity of an item from inventory.

        Args:
            item (str): Name of the item
            qty (int): Quantity to remove (must be positive)
        """
        if item not in self.stock_data:
            print(f"Warning: '{item}' does not exist in inventory.")
            return

        if not isinstance(qty, int) or qty <= 0:
            print("Error: Quantity to remove must be a positive integer.")
            return

        self.stock_data[item] -= qty
        if self.stock_data[item] <= 0:
            del self.stock_data[item]

    def get_qty(self, item):
        """Return the quantity of a specific item."""
        return self.stock_data.get(item, 0)

    def load_data(self, file="inventory.json"):
        """Load inventory data from a JSON file."""
        try:
            with open(file, "r", encoding="utf-8") as f:
                self.stock_data = json.load(f)
        except FileNotFoundError:
            print("Warning: No previous inventory file found.")
        except json.JSONDecodeError:
            print("Error: Inventory file is corrupted.")

    def save_data(self, file="inventory.json"):
        """Save inventory data to a JSON file."""
        try:
            with open(file, "w", encoding="utf-8") as f:
                json.dump(self.stock_data, f, indent=4)
        except IOError:
            print("Error: Unable to save inventory data.")

    def print_data(self):
        """Print a report of current inventory."""
        print("Items Report")
        if not self.stock_data:
            print("(Inventory is empty)")
        for item, qty in self.stock_data.items():
            print(f"{item} -> {qty}")

    def check_low_items(self, threshold=5):
        """Return a list of items with stock below threshold."""
        return [item for item, qty in self.stock_data.items() if qty < threshold]


def main():
    """Demonstrate inventory system usage."""
    inv = InventorySystem()
    inv.add_item("apple", 10)
    inv.add_item("banana", 2)
    inv.add_item(123, "ten")  # Handled safely
    inv.remove_item("apple", 3)
    inv.remove_item("orange", 1)
    print("Apple stock:", inv.get_qty("apple"))
    print("Low items:", inv.check_low_items())
    inv.save_data()
    inv.load_data()
    inv.print_data()


if __name__ == "__main__":
    main()
