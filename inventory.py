# creating the inv class where we will store data. 
class Inventory:
    def __init__(self): #py list
        self.products = []

    #adds prodcuts
    def add_product(self, product):
        self.products.append(product)

    #display products method
    def display_inv(self):
        if not self.products:
            print("No items in the inventory.")
            return

        for product in self.products:
            print(product)