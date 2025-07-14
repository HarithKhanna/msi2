from Session14 import Car
from Session14A import Car_lists

list=Car_lists()

car1=Car(name='Harrier EV')
car2=Car(name='BE 6')
car3=Car(name='Windsor Ev')

list.add(Car=car1)
list.add(Car=car2)
list.add(Car=car3)

# print("car1 Hashcode: ",id(car1))
# print("car2 Hashcode: ",id(car2))
# print("car3 Hashcode: ",id(car3))

# print(vars(list))
# 
# list.delete_head()
# 
# print(vars(list))
# 
# list.delete_tail()
# 
# print(vars(list))

car4=Car(name='Comet EV')
car5=Car(name='Nexon EV')

list.add_in_front(Car=car4)
list.add_in_between(Car=car5,position=3)

list.iterate()
