from product import Product
from inventory import Inventory

#creates inventory
inventory = Inventory()


# test adding products

card1 = Product(
    "PK001",
    "Charizard",
    "151",
    "Pokemon Card",
    2,
    10.00,
    25.00
)

card2 = Product(
    "PK002",
    "Pikachu",
    "Paldea Evolved",
    "Pokemon Card",
    1,
    5.00,
    12.00
)


#add to inv
inventory.add_product(card1)
inventory.add_product(card2)


#display
print("\n===== POKEMON INVENTORY =====")
inventory.display_inv()