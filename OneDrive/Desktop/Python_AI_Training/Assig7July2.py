# Circular doubly linked list
# function -> update quantity of product
#             if quantity is updated as 0 -> delete from list 
# Sorting -> Price/Quantity High to Low or Low to high 
# Search
# Filter

class ShoppingCart:
    
    def __init__(self):
        self.head=None
        self.tail=None
        self.size=0

    def add_to_cart(self,Product):
        self.size += 1
        if self.head==None:
            self.head=Product
            self.tail=Product
        else:
            self.tail.next=Product
            self.head.prev=Product
            Product.next=self.head
            Product.prev=self.tail
            self.tail=Product

    def iterate(self,direction=0):
        if direction==0:
            Product = self.head
            print(Product)
            while Product.next != self.head:
                Product = Product.next
                print(Product)
        elif direction==-1:
            Product = self.tail
            print(Product)
            while Product.prev != self.tail:
                Product = Product.prev
                print(Product)

    def update_quantity(self,name=None, brand=None, quantity=None):
        Product = self.head
        if Product.name==name and Product.brand==brand:
                Product.quantity = quantity
        while Product.next != self.head:
            Product=Product.next
            if Product.name==name and Product.brand==brand:
                Product.quantity = quantity

        
        if Product.quantity==0:
            if Product != self.head and Product != self.tail:    
                Product.prev.next= Product.next
                Product.next.prev= Product.prev
                size -= 1

            elif Product == self.head:         
                self.head=self.head.next
                self.tail.next=self.head
                self.head.prev=self.tail

                self.size -= 1

            elif Product == self.tail:
                self.tail=self.tail.prev
                self.tail.next=self.head
                self.head.prev=self.tail

                self.size -= 1

    def inc_dec_quantity(self, name=None, brand=None):
        sign=input("Enter '+' if you want to increment or '-' if you want to decrement quantity: ")
        Product = self.head
        if Product.name==name and Product.brand==brand:
                if sign== "+":
                    Product.quantity += 1
                elif sign == "-":
                    Product.quantity -= 1

        while Product.next != self.head:
            Product=Product.next
            if Product.name==name and Product.brand==brand:
                if sign== "+":
                    Product.quantity += 1
                elif sign == "-":
                    Product.quantity -= 1

        if Product.quantity==0:
            if Product != self.head and Product != self.tail:    
                Product.prev.next= Product.next
                Product.next.prev= Product.prev
                size -= 1

            elif Product == self.head:         
                self.head=self.head.next
                self.tail.next=self.head
                self.head.prev=self.tail

                self.size -= 1

            elif Product == self.tail:
                self.tail=self.tail.prev
                self.tail.next=self.head
                self.head.prev=self.tail

                self.size -= 1

    def sort_price(self,direction=0):
        if direction==0:
            for outer in range(self.size-1):
                current=self.head
                for _ in range(self.size-outer-1):
                    nextL=current.next
                    if current.price > nextL.price:
                        current.name, nextL.name = nextL.name, current.name
                        current.brand, nextL.brand = nextL.brand, current.brand
                        current.price, nextL.price = nextL.price, current.price
                        current.quantity, nextL.quantity = nextL.quantity, current.quantity
                        current.rating, nextL.rating = nextL.rating, current.rating
                    
                    current=current.next
                    nextL=nextL.next
        else:
            for outer in range(self.size-1):
                current=self.head
                for _ in range(self.size-outer-1):
                    nextL=current.next
                    if current.price < nextL.price:
                        current.name, nextL.name = nextL.name, current.name
                        current.brand, nextL.brand = nextL.brand, current.brand
                        current.price, nextL.price = nextL.price, current.price
                        current.quantity, nextL.quantity = nextL.quantity, current.quantity
                        current.rating, nextL.rating = nextL.rating, current.rating
                    
                    current=current.next
                    nextL=nextL.next
    
    def sort_Quantity(self,direction=0):
        if direction==0:
            for outer in range(self.size-1):
                current=self.head
                for _ in range(self.size-outer-1):
                    nextL=current.next
                    if current.quantity > nextL.quantity:
                        current.name, nextL.name = nextL.name, current.name
                        current.brand, nextL.brand = nextL.brand, current.brand
                        current.price, nextL.price = nextL.price, current.price
                        current.quantity, nextL.quantity = nextL.quantity, current.quantity
                        current.rating, nextL.rating = nextL.rating, current.rating
                    
                    current=current.next
                    nextL=nextL.next
        else:
            for outer in range(self.size-1):
                current=self.head
                for _ in range(self.size-outer-1):
                    nextL=current.next
                    if current.quantity < nextL.quantity:
                        current.name, nextL.name = nextL.name, current.name
                        current.brand, nextL.brand = nextL.brand, current.brand
                        current.price, nextL.price = nextL.price, current.price
                        current.quantity, nextL.quantity = nextL.quantity, current.quantity
                        current.rating, nextL.rating = nextL.rating, current.rating
                    
                    current=current.next
                    nextL=nextL.next

    def search(self, name=None, brand=None):
        flag=False
        Product = self.head
        if Product.name==name and Product.brand==brand:
                flag=True
                print("Product Found")
                print(Product)

        while Product.next != self.head:
            Product=Product.next
            if Product.name==name and Product.brand==brand:
                flag=True
                print("Product Found")
                print(Product)
            
        
        if flag==True:
            print("product not found")

    def Filter(self, name=None):
        Product=self.head
        if Product.name == name:
                print(Product)

        while Product.next != self.head:
            Product=Product.next
            if Product.name == name:
                print(Product)
 

        
# Create a function, to apply promo code on the list of products
# and give suitable discounts 

    def promo_code(self,Promo=None):
        Total_price=0
        Discounted_Price=0
        Product=self.head

        if Promo == 'FLAT10':
            Total_price += Product.price * Product.quantity
            Product.price = Product.price * 0.90
            Discounted_Price += Product.price * Product.quantity
        
            while Product.next != self.head:
                Total_price += Product.price * Product.quantity
                Product.price = Product.price * 0.90
                Discounted_Price += Product.price * Product.quantity

                Product= Product.next
            
            print('Total_price: ',Total_price)
            print('Discounted_Price: ',Discounted_Price)
            
        
        elif Promo == 'SUPERDEAL':
            Total_price += Product.price * Product.quantity
            Product.price = Product.price - 100 
            Discounted_Price += Product.price * Product.quantity
        
            while Product.next != self.head:
                Total_price += Product.price * Product.quantity
                Product.price = Product.price - 100 
                Discounted_Price += Product.price * Product.quantity

                Product= Product.next
            
            print('Total_price: ',Total_price)
            print('Discounted_Price: ',Discounted_Price)

        else: 
            print("Promo code INVALID!!")