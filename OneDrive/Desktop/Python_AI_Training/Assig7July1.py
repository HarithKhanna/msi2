"""
    Assignment: Shopping Cart as Circular doubly linked list 
    Scenario: Amazon eCommerce Webapp
"""

# Product will have quantity and price as 2 important attribute 
# other than you choose
class Product:
    
    def __init__(self, name=None, brand=None, price=0, quantity=0, rating=0):
        self.name=name
        self.brand=brand
        self.price=price
        self.quantity=quantity
        self.rating=rating
        self.prev=None
        self.next=None

    def __str__(self):
        product_string = """
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Product: {}
Brand: {}
Price: {}
Quantity: {}
Rating: {}
vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
""".format(self.name, self.brand, self.price, self.quantity, self.rating)
        
        return product_string

