"""
    OOPS
        Has-A relationship between objects 
    -----------------------------------------------------------------
        Restaurant
    -----------------------------------------------------------------
        1 Restaurant has 1 Menu                |     1 to 1
        1 Menu has many Dishes                 |     1 to many
    -----------------------------------------------------------------
        Many Users listen to many Artists      |     many to many
        Many Artists have many Songs           |     many to many
    -----------------------------------------------------------------
        
    
            Object     | Attributes i.e. data associated with object
    -----------------------------------------------------------------
            Restaurant | name, phone, email, address, rating, price_per_person, menu
            Menu       | name, dishes, numberOfDishes
            Dish       | name, pricing, rating
"""

class Dish:

    def __init__(self, name='NA', pricing=0, rating=0):
        # LHS self.name -> in the object we will create an attribute name
        # RHS name (this is the input which we can pass in the constructor as value) 
        self.name=name
        self.pricing=pricing
        self.rating=rating

    # self will always be available as first input
    # in all the functions, created inside the class

    def show(self):
        print("-----------DISH---------------")
        print("name: ", self.name)
        print("pricing: ", self.pricing)
        print("rating: ", self.rating)   
        print("------------------------------")
        print()

"""
# LHS: dish1 -> is a reference variable, which holds the hashcode for the object
# RHS: Dish() -> execution of constructor, with default values
dish1=Dish()
dish2=Dish('Paneer Tikka',300,4.5)     
dish3=Dish('Noodles',150,4.1)

print('dish1: ',dish1)
print('dish2: ',dish2)
print('dish3: ',dish3)

dish1.show()
dish2.show()
dish3.show()

"""