# Waste Food Management System for Restaurants & NGOs

food_items = []

def add_food():
    print("\n--- Add Remaining Food ---")
    name = input("Enter food name: ")
    quantity = input("Enter quantity (kg/plates): ")
    pickup_time = input("Enter pickup time: ")

    food = {
        "name": name,
        "quantity": quantity,
        "pickup_time": pickup_time,
        "available": True
    }

    food_items.append(food)
    print("Food item added successfully!\n")


def view_food():
    print("\n--- Available Food Items ---")
    if not food_items:
        print("No food items available.\n")
        return

    for i, food in enumerate(food_items):
        status = "Available" if food["available"] else "Taken"
        print(f"{i+1}. {food['name']} - {food['quantity']} - Pickup: {food['pickup_time']} - {status}")
    print()


def request_food():
    print("\n--- NGOs Request Food ---")
    view_food()

    choice = int(input("Enter food number to request: ")) - 1
    amount=int(input("enter amount of food:")-1)
    if 0 <= choice < len(food_items):
        if food_items[choice]["available"]:
            food_items[choice]["available"] = False
            print(f"\nYou have successfully requested: {food_items[choice]['name']}\n")
        else:
            print("\nThis food item is already taken.\n")
    else:
        print("Invalid choice!\n")


def main():
    while True:
        print("===== Waste Food Management System =====")
        print("1. Add Remaining Food (Restaurant)")
        print("2. View Available Food (NGOs)")
        print("3. Request Food (NGOs)")
        print("4. Exit")

        option = input("Enter your choice: ")

        if option == "1":
            add_food()
        elif option == "2":
            view_food()
        elif option == "3":
            request_food()
        elif option == "4":
            print("Thank you! Exiting system...")
            break
        else:
            print("Invalid option! Try again.\n")


if __name__ == "__main__":
    main()