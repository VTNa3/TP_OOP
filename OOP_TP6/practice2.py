class Product:
    def __init__(self, name, price, quantity):
        self.__name = name
        self.__price = price
        self.__quantity = quantity

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    def set_price(self, price):
        self.__price = price

    def set_quantity(self, quantity):
        self.__quantity = quantity

    @staticmethod
    def display_inventory(inventory):
        for item in inventory:
            total_value = item.get_price() * item.get_quantity()
            print("\t------------------------------")
            print(f"\tProduct: {item.get_name()}")
            print(f"\tPrice: ${item.get_price():.2f}")
            print(f"\tQuantity: {item.get_quantity()}")
            print(f"\tTotal Value: ${total_value:.2f}")


inventory = []

while True:
    print("***************Welcome to the Product Inventory System!*****************")

    print("Current Inventory:")
    if not inventory:
        print("Inventory is empty")
    else:
        Product.display_inventory(inventory)

    decision = input("Do you want to add/remove/no product? (add/remove/no): ").strip().lower()
    if decision == "no":
        print("All of your items in the inventory:")
        if not inventory:
            print("Inventory is empty")
        else:
            Product.display_inventory(inventory)
        print("Exiting the program.")
        break

    elif decision == "add":
        print("\tYou can add a product to the inventory.")

        name = input("Enter product name: ").strip()
        price = float(input("Enter product price: "))
        while price < 0:
            print("Price cannot be negative. Please enter a valid price.")
            price = float(input("Enter product price: "))

        quantity = int(input("Enter product quantity: "))
        while quantity < 0:
            print("Quantity cannot be negative. Please enter a valid quantity.")
            quantity = int(input("Enter product quantity: "))

        item = Product(name, price, quantity)
        inventory.append(item)
        print("Product added to inventory.")

    elif decision == "remove":
        if not inventory:
            print("Inventory is empty. No products to remove.")
            continue

        while True:
            remove_stock = input("Enter item to remove or 'not item' to exit: ").strip()
            if remove_stock == "not item":
                break

            matched_item = None
            for prod in inventory:
                if prod.get_name() == remove_stock:
                    matched_item = prod
                    break

            if matched_item is None:
                print("Item not found. No stock removed.")
                continue

            remove_quantity = int(input("Enter quantity to remove: "))
            if remove_quantity < 0:
                print("Quantity to remove cannot be negative.")
            elif remove_quantity <= matched_item.get_quantity():
                new_qty = matched_item.get_quantity() - remove_quantity
                matched_item.set_quantity(new_qty)
                print(f"Removed {remove_quantity} from {matched_item.get_name()}. After removed quantity: {new_qty}")

                if new_qty == 0:
                    print(f"{matched_item.get_name()} is out of stock. Removing from inventory.")
                    inventory.remove(matched_item)

                break
            else:
                print("Not enough stock to remove that quantity.")
                print(f"Current stock of {matched_item.get_name()}: {matched_item.get_quantity()}")