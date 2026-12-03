"""Track a sample inventory in memory for one terminal session."""


def register_product(inventory, code, name):
    if not code or not name:
        raise ValueError("Enter a product code and name.")
    if code in inventory:
        raise ValueError("This product code already exists.")

    inventory[code] = {"name": name, "quantity": 0}


def record_movement(inventory, history, code, movement_type, quantity):
    if code not in inventory:
        raise ValueError("Product not found.")
    if movement_type not in ("inbound", "outbound"):
        raise ValueError("Invalid movement type.")
    if type(quantity) is not int or quantity <= 0:
        raise ValueError("Quantity must be a positive integer.")

    product = inventory[code]
    previous_balance = product["quantity"]
    if movement_type == "inbound":
        balance = previous_balance + quantity
    else:
        if quantity > previous_balance:
            raise ValueError("Not enough stock.")
        balance = previous_balance - quantity

    product["quantity"] = balance
    history.append(
        {"code": code, "type": movement_type, "quantity": quantity, "balance": balance}
    )
    return balance


def list_inventory(inventory):
    if not inventory:
        print("No products registered.")
    for code, product in sorted(inventory.items()):
        print(f"{code}: {product['name']} | {product['quantity']} units")


def list_history(history):
    if not history:
        print("No stock movements recorded.")
    for movement in history:
        print(
            f"{movement['code']} | {movement['type']} | "
            f"{movement['quantity']} units | balance: {movement['balance']} units"
        )


def main():
    inventory = {}
    history = []

    while True:
        print("\n1 Register | 2 Stock in | 3 Stock out | 4 Inventory | 5 History | 0 Exit")
        choice = input("Option: ").strip()

        try:
            if choice == "1":
                code = input("Product code: ").strip().upper()
                name = input("Product name: ").strip()
                register_product(inventory, code, name)
                print("Product registered.")
            elif choice in ("2", "3"):
                code = input("Product code: ").strip().upper()
                try:
                    quantity = int(input("Whole-number quantity: ").strip())
                except ValueError:
                    raise ValueError("Enter a whole-number quantity.") from None
                movement_type = "inbound" if choice == "2" else "outbound"
                balance = record_movement(inventory, history, code, movement_type, quantity)
                print(f"Movement recorded. Balance: {balance} units.")
            elif choice == "4":
                list_inventory(inventory)
            elif choice == "5":
                list_history(history)
            elif choice == "0":
                return
            else:
                print("Invalid option.")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
