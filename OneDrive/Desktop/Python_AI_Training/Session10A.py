class Menu:

    def __init__(self,name='NA', dishes=[], number_of_dishes=0):
        self.name=name
        self.dishes=dishes
        self.number_of_dishes=number_of_dishes

    def show(self):
        print("~~~~~~~~~~~~MENU~~~~~~~~~~~~~~")        
        print("Name: ",self.name)
        print("Dishes: ")
        for index in range(len(self.dishes)):
            self.dishes[index].show()
        print("Number of Dishes: ", self.number_of_dishes)
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print()