class Car:

    def __init__(self, name='', brand='', price=0, range=0, hp=0):
        self.name=name
        self.brand=brand
        self.price=price
        self.range=range
        self.hp=hp
        self.next=None
        self.prev=None

    def user_input(self, name='', brand='', price=0, range=0, hp=0):
        self.name=input("Enter car name: ")
        self.brand=input("Enter car brand: ")
        self.price=int(input("Enter car price: "))
        self.range=int(input("Enter car range: "))
        self.hp=int(input("Enter car HP: "))

    def __str__(self):

        car_string = """
~~~~~~~~~~~~~{}~~~~~~~~~~~~~~~
Brand: {}
Price: {}
Range:{}
HP: {}
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
        """.format(self.name,self.brand,self.price,self.range,self.hp)
         
        return car_string
    
# car=Car(name='Harrier EV',brand='Tata',price=23.8,range=400,hp=100)
# print(car)
