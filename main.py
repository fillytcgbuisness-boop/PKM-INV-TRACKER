from product import Product
from inventory import Inventory

#creates inventory
inventory = Inventory()

#function that validates inputs
#prompts fetches the prompt being asked number type would fetch : int, float, ect
def get_number(prompt, number_type):
    while True:
        try:
            value = number_type(input(prompt))#placeholders for the real variables

            if value < 0:
                print("Please enter a positive number.")
            else:
                return value

        except ValueError: #if there is an error with the data type
            print("Invalid input. Please enter a number.")

#making main menu
while True: #runs loop forever till told to stop
    print("\n===== POKEMON INVENTORY MANAGER =====")
    print("1. Add product")
    print("2. Display inventory")
    print("3. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        print("\nAdd product selected")

        #variables for product class to be added
        sku = input("Enter SKU: ")
        name = input("Enter product name: ")
        set_name = input("Enter set name: ")
        category = input("Enter category: ")
        quantity = get_number("Enter quantity: ", int)
        purchase_price = get_number("Enter purchase price: ", float)
        market_value = get_number("Enter market value: ", float)

        #sets the info to a product object
        product = Product(
            sku, name, set_name, category,
            quantity, purchase_price, market_value
        )


        inventory.add_product(product)
        print("\nProduct added")

    #display inventory duhhh
    elif choice == "2":
        print("\n=== YOUR INVENTORY ===")
        inventory.display_inv()

    #close inv duh
    elif choice == "3":
        print("\nClosing inventory manager")
        break 

    else:
        print("\nInvalid option, please try again.")