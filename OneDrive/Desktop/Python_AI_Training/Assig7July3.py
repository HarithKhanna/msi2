from Assig7July1 import Product
from Assig7July2 import ShoppingCart

Shopping_Cart=ShoppingCart()

product1=Product(name='Shoes',brand='Nike',price=12000,quantity=1,rating=4.7)
product2=Product(name='Shirt',brand='Louis Phillipe',price=7000,quantity=3,rating=4.3)
product3=Product(name='T-Shirt',brand='Puma',price=4000,quantity=4,rating=4.0)
product4=Product(name='Power Bank',brand='Daily Objects',price=5000,quantity=1,rating=4.5)
product5=Product(name='Headphones',brand='Sony',price=25000,quantity=1,rating=4.1)
product6=Product(name='T-Shirt',brand='Aero Postale',price=3500,quantity=2,rating=4.9)
product7=Product(name='Shoes',brand='Adidas',price=10000,quantity=1,rating=4.4)

Shopping_Cart.add_to_cart(Product=product1)
Shopping_Cart.add_to_cart(Product=product2)
Shopping_Cart.add_to_cart(Product=product3)
Shopping_Cart.add_to_cart(Product=product4)
Shopping_Cart.add_to_cart(Product=product5)
Shopping_Cart.add_to_cart(Product=product6)
Shopping_Cart.add_to_cart(Product=product7)

#Shopping_Cart.update_quantity(name="T-Shirt",brand="Puma",quantity=2)
#Shopping_Cart.iterate()

#Shopping_Cart.inc_dec_quantity(name='Shoes',brand='Adidas')
#Shopping_Cart.iterate()

#Shopping_Cart.Filter(name='Shoes')

#Shopping_Cart.search(name='Shirt',brand='Louis Phillipe')

#Shopping_Cart.sort_Quantity()
#Shopping_Cart.sort_price()
#Shopping_Cart.iterate()

#Shopping_Cart.promo_code(Promo='FLAT10')
