#creating product class
class Product:
    def __init__(self, sku, name, set_name, category, quantity, purchase_price, market_value):

        self.sku = sku
        self.name = name
        self.set_name = set_name
        self.category = category
        self.quantity = quantity
        self.purchase_price = purchase_price
        self.market_value = market_value

#simple profit calculation method
    def calculate_profit(self):
        return (self.market_value - self.purchase_price) * self.quantity

#this method tells the product class how to print its objects. the class will always refer to the str supermethod for printing
    def __str__(self):
        return (
            f"SKU: {self.sku} | "
            f"Name: {self.name} | "
            f"Set: {self.set_name} | "
            f"Quantity: {self.quantity}"
        )

