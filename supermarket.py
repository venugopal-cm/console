inventory = {}

def view_items():
    print("\n========== View Items ==========")
    if not inventory:
        print("The number of items in the inventory are: 0")
    else:
        print(f"The number of items in the inventory are: {len(inventory)}")
        print("Here are all the items available in the supermarket:")
        for name, data in inventory.items():
            print(f"name: {name}")
            print(f"quantity: {data['quantity']}")
            print(f"price: {data['price']}\n")
    input("Press enter to continue...")

def add_item():
    print("\n========== Add Items ==========")
    name = input("Item name: ").strip()
    quantity = input("Item quantity: ").strip()
    price = input("Price: ").strip()
    
    if not quantity.isdigit() or not price.isdigit():
        print("Quantity and price should be digits only.")
        input("Press enter to continue...")
        return

    inventory[name] = {'quantity': int(quantity), 'price': int(price)}
    print("Item has been successfully added.")
    input("Press enter to continue...")

def purchase_items():
    print("\n========== Purchase Items ==========")
    if not inventory:
        print("No items to purchase from.")
        input("Press enter to continue...")
        return

    for name, data in inventory.items():
        print(f"name: {name}, quantity: {data['quantity']}, price: {data['price']}")
    input("Press enter to continue...")

def search_item():
    print("\n========== Search Items ==========")
    name = input("Enter the item name to search in inventory: ").strip()
    if name in inventory:
        print(f"The item {name} is displayed below with its details")
        print(f"{{'name': '{name}', 'quantity': {inventory[name]['quantity']}, 'price': {inventory[name]['price']}}}")
    else:
        print("Item not found.")
    input("Press enter to continue...")

def edit_item():
    print("\n========== Edit Items ==========")
    name = input("Enter the name of the item that you want to edit: ").strip()
    if name in inventory:
        print(f"Here are the current details of {name}")
        print(f"{{'name': '{name}', 'quantity': {inventory[name]['quantity']}, 'price': {inventory[name]['price']}}}")

        new_quantity = input("Item quantity: ").strip()
        new_price = input("Price: ").strip()
        
        if not new_price.isdigit():
            print("Price should only be in digits")
        else:
            inventory[name]['quantity'] = int(new_quantity)
            inventory[name]['price'] = int(new_price)
            print("Item has been successfully updated.")
            print(f"{{'name': '{name}', 'quantity': {inventory[name]['quantity']}, 'price': {inventory[name]['price']}}}")
    else:
        print("Item not found.")
    input("Press enter to continue...")

while True:
    print("\n========== Supermarket Management System ==========")
    print("1. View items")
    print("2. Add items for sale")
    print("3. Purchase items")
    print("4. Search items")
    print("5. Edit items")
    print("6. Exit")

    choice = input("Enter the number of your choice: ")

    if choice == '1':
        view_items()
    elif choice == '2':
        add_item()
    elif choice == '3':
        purchase_items()
    elif choice == '4':
        search_item()
    elif choice == '5':
        edit_item()
    elif choice == '6':
        print("Process finished with exit code 0")
        break
    else:
        print("Invalid choice. Try again.")
