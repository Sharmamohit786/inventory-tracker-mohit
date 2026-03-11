class InventoryTracker:
    def __init__(self):
        self.items = {}

    def add_item(self, item_name, quantity):
        self.items[item_name] = quantity

    def display_inventory(self):
        for item, quantity in self.items.items():
            print(f"{item}: {quantity}")

    def checkStockLevel(self, item_name):
        if item_name in self.items:
            print(f"Stock level for {item_name}: {self.items[item_name]}")
        else:
            print(f"{item_name} not found in inventory.")

    def alertLowStock(self, threshold=5):
        for item, quantity in self.items.items():
            if quantity < threshold:
                print(f"Alert: {item} is low on stock ({quantity} left)")