from Session10 import Dish
from Session10A import Menu
from Session10B import Restaurant

dish1=Dish()
dish2=Dish('Paneer Tikka',300,4.5)     
dish3=Dish('Noodles',150,4.1)

# List of dishes
#         0      1      2
my_dishes=[dish1, dish2, dish3]
#print("Dishes: ",dishes)
#print("Dishes hashcode: ",id(dishes))

menu=Menu('Indian Menu', my_dishes, len(my_dishes))    #1 to many mapping 

restaurant=Restaurant('Johns Cafe','+91 99999 11111','johnscafe@example.com', 'Redwood Shores', 4.5, 500, menu)     #1 to 1 mapping

restaurant.show()




