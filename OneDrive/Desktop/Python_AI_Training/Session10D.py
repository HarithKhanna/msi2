from Session10 import Dish
from Session10A import Menu
from Session10B import Restaurant

# dish1=Dish()
# dish2=Dish('Paneer Tikka',300,4.5)     
# dish3=Dish('Noodles',150,4.1)

# my_dishes=[Dish(),
#             Dish('Paneer Tikka',300,4.5),
#               Dish('Noodles',150,4.1)
#               ]

# menu=Menu('Indian Menu',
#           [Dish(),
#             Dish('Paneer Tikka',300,4.5),
#               Dish('Noodles',150,4.1)
#               ], 
#                 3)    

restaurant=Restaurant('Johns Cafe','+91 99999 11111','johnscafe@example.com', 'Redwood Shores', 4.5, 500, 
                      menu=Menu(name='Indian Menu',
                                dishes=[
                                        Dish(),
                                        Dish('Paneer Tikka',300,4.5),
                                        Dish('Noodles',150,4.1)
                                        ], 
                                number_of_dishes=3
                                  )
                        )  
restaurant.show()