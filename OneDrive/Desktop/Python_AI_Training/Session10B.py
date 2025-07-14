class Restaurant:

    def __init__(self, name='NA', phone='NA', email='NA', address='NA', rating=0, price_per_person=0, menu=None):
        self.name=name
        self.phone=phone
        self.email=email
        self.address=address
        self.rating=rating
        self.price_per_person=price_per_person
        self.menu=menu

    def show(self):
        print("^^^^^^^^^RESTAURANT^^^^^^^^^^^")
        print("Name: ",self.name)
        print("phone: ",self.phone)
        print("email: ",self.email)
        print("address: ",self.address)
        print("rating: ",self.rating)
        print("price_per_person: ",self.price_per_person)
        print("Menu: ")
        self.menu.show()
        print("^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^")
        print()
        