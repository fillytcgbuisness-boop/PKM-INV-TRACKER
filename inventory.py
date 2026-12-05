# creating the inv class where we will store data. 
class Inventory:
    def __init__(self): #py list when inv is called this auto runs thanks to init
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

     # searches for product using part of name / linear search
    def search_by_name(self, search_term):
        results = []#empty list for matches

        for product in self.products:
            if search_term.lower() in product.name.lower(): #if the term is in the name
                results.append(product)#add product to result list

        return results

        # searches products by set name using same search
    def search_by_set(self, search_term):
        results = []

        for product in self.products:
            if search_term.lower() in product.set_name.lower():
                results.append(product)

        return results