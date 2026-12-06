from product import Product
from inventory import Inventory
from hash_table import HashTable
from mergesort import merge_sort

#creates inventory and has table
inventory = Inventory()
hash_table = HashTable()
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

#making main menu / main loop
while True: 
    print("\n===== POKEMON INVENTORY MANAGER =====")
    print("1. Add product")
    print("2. Display inventory")
    print("3. Search")
    print("4. Update items")
    print("5. Delete Product")
    print("6. Sort products")
    print("7. Exit")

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
        hash_table.insert(product.name, product)
        print("\nProduct added")

#display inventory duhhh
    elif choice == "2":
        print("\n=== YOUR INVENTORY ===")
        inventory.display_inv()


#search algo
    elif choice == "3":
        print("\n=== SEARCH PRODUCTS ===")
        print("1. Exact card name (Quickest)")
        print("2. Partial card name")
        print("3. Set name")
        print("4. Category")

        search_choice = input("Choose search type: ")
        search_term = input("Enter search term: ")

        if search_choice == "1":
            results = hash_table.search(search_term)

        elif search_choice == "2":
            results = inventory.search_by_name(search_term)

        elif search_choice == "3":
            results = inventory.search_by_set(search_term)

        elif search_choice == "4":
            results = inventory.search_by_category(search_term)

        else:
            print("Invalid search option.")
            continue

        if results:
            print("\n=== SEARCH RESULTS ===")
            for product in results:
                print(product)
        else:
            print("No matching products found.")


    elif choice == "4":
        print("\n=== UPDATE PRODUCT ===")
        card_name = input("Enter card name: ")
        results = hash_table.search(card_name)

        if not results:
            print("No matching products found.")
            continue

        print("\n=== MATCHING PRODUCTS ===")
        number = 1

        for product in results:
            print(number, product.name, "-", product.set_name)
            number += 1

        choice1 = get_number("Choose product number: ", int)

        if choice1 < 1 or choice1 > len(results):
            print("Invalid selection.")
            continue

        product_to_update = results[choice1 - 1] #py list start from 0 our list 
        #start from 1 cuz num=1

        print("\nWhat would you like to update?")
        print("1. Card name")
        print("2. Set name")
        print("3. Category")
        print("4. SKU")
        print("5. Quantity")
        print("6. Purchase price")
        print("7. Market value")

        choice2 = input("Choose an option: ")
        if choice2 == "1":
            field = "name"
            new_value = input("Enter new card name: ")

        elif choice2 == "2":
            field = "set_name"
            new_value = input("Enter new set name: ")

        elif choice2 == "3":
            field = "category"
            new_value = input("Enter new category: ")

        elif choice2 == "4":
            field = "sku"
            new_value = input("Enter new SKU: ")

        elif choice2 == "5":
            field = "quantity"
            new_value = get_number("Enter new quantity: ", int)

        elif choice2 == "6":
            field = "purchase_price"
            new_value = get_number("Enter new purchase price: ", float)

        elif choice2 == "7":
            field = "market_value"
            new_value = get_number("Enter new market value: ", float)

        else:
            print("Invalid option.")
            continue

        old_name = product_to_update.name
        inventory.update_product(product_to_update, field, new_value)
        #above code updates products list

        if field == "name":
             hash_table.update_name(old_name, product_to_update.name, product_to_update)
        #above updates hash table had to add update

        print("Product updated")




    #product delete 
    elif choice == "5":
        print("\n=== DELETE PRODUCT ===")

        if not inventory.products:
            print("Inventory is empty")
            continue

        number = 1

        for product in inventory.products:
            print(number, product)
            number += 1

        selection = get_number("Choose product to delete: ", int)

        if selection < 1 or selection > len(inventory.products):
            print("Invalid selection.")
            continue

        product_to_delete = inventory.products[selection - 1]

        hash_table.delete_product(product_to_delete)
        inventory.delete_product(product_to_delete)

        print("Product deleted")


    #sort 
    elif choice == "6":
        print("\n=== SORT INVENTORY ===")
        print("1. Market value")
        print("2. Purchase price")
        print("3. Quantity")

        sort_choice = input("Choose sorting option: ")

        if sort_choice == "1":
            sort_by = "market_value"

        elif sort_choice == "2":
            sort_by = "purchase_price"

        elif sort_choice == "3":
            sort_by = "quantity"

        else:
            print("Invalid option.")
            continue

        inventory.products = merge_sort(inventory.products, sort_by)

        print("\nInventory sorted!")
        inventory.display_inv()

#close inv duh
    elif choice == "7":
        print("\nClosing inv manager")
        break 


    else:
        print("\nInvalid option please try again.")