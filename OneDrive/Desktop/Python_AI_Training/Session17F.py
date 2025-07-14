# Think of Object 
# Visitors: name, phone, purpose, meet_to

class Visitors:

    def __init__(self, name=None, phone=None, purpose=None, meet_to=None):
        self.name = name
        self.phone = phone
        self.purpose = purpose
        self.meet_to = meet_to

    def add_visitor(self):
        self.name=input('Enter your name: ')
        self.phone=input('Enter your Phone: ')
        self.purpose=input('Enter your Purpose to meet: ')
        self.meet_to=input('Enter name of person, you wish to meet: ')

    def to_csv(self):
        # csv = '{},{},{},{}\n'.format(self.name, self.phone, self.purpose, self.meet_to)
        # return csv
        return '{},{},{},{}\n'.format(self.name, self.phone, self.purpose, self.meet_to)