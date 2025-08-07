def display_parking(lot):
    print("\nParking Area:")
    for row in lot:
        print("\t".join(row))
    print() 


def create_parking_lot(rows, cols):
    
    return [["[ ]" for _ in range(cols)] for _ in range(rows)]


def get_int(prompt, min_val=None, max_val=None):
    while True:
        try:
            value = int(input(prompt))
            if (min_val is not None and value < min_val) or \
               (max_val is not None and value > max_val):
                print(f"Please enter a number between {min_val} and {max_val}.")
                continue
            return value
        except ValueError:
            print("Invalid input – please enter a whole number.")


def main():
    print("=== Welcome to the Car Parking System ===")

    rows = get_int("Enter the number of rows: ", 1)
    cols = get_int("Enter the number of columns: ", 1)

    parking_lot = create_parking_lot(rows, cols)
    parked_vehicles = {}          

    while True:
        print("\nMenu:")
        print("1. Park Vehicle")
        print("2. Remove Parked Vehicle")
        print("3. Show Parking Area")
        print("4. Exit")
        choice = input("Enter your choice (1‑4): ").strip()

        if choice == "1":
            print("\nVehicle types: 1. Car  2. Bike  3. Truck")
            v_type = input("Enter vehicle type (1/2/3): ").strip()
            if v_type not in {"1", "2", "3"}:
                print("Invalid vehicle type.")
                continue

            plate = input("Enter vehicle licence plate: ").strip()
            if plate in parked_vehicles:
                print("That plate is already parked.")
                continue

            display_parking(parking_lot)

            col = get_int(f"Choose a column (0‑{cols-1}): ", 0, cols-1)
            row = get_int(f"Choose a row (0‑{rows-1}): ", 0, rows-1)

            if parking_lot[row][col] == "[ ]":
                symbol = {"1": "[C]", "2": "[B]", "3": "[T]"}[v_type]
                parking_lot[row][col] = symbol
                parked_vehicles[plate] = (row, col)
                print(f"Vehicle {plate} parked at row {row}, column {col}.")
            else:
                print("That spot is already taken.")

        elif choice == "2":
            plate = input("Enter licence plate to remove: ").strip()
            if plate not in parked_vehicles:
                print("Vehicle not found.")
                continue

            row, col = parked_vehicles.pop(plate)
            parking_lot[row][col] = "[ ]"
            print(f"Vehicle {plate} removed from row {row}, column {col}.")

        elif choice == "3":
            display_parking(parking_lot)

        elif choice == "4":
            print("Thank you for using the parking system. Goodbye!")
            break

        else:
            print("Invalid choice – please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
