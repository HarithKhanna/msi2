"""
    Application
"""

# Model
from Session18A import Sportsmen

# Controller
from Session18B import FIle_Helper

# View + Controller 
class Sportsmen_App:

    def __init__(self):
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("Welcome to Sportmen List App")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

        # Create a file helper object, which is an attribute of Sportsmen_App 
        self.file_helper=FIle_Helper()
        print("File Size: ",self.file_helper.file_size(),' bytes')


    def show_menu(self):
        while True:
            print("~~~~~~~~~~~SELECT OPTION~~~~~~~~~~~~")
            print("1. Enter a player details")
            print("2. View Sportsmen List")
            print("3. Quit")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            choice=int(input("Enter your choice: "))

            if choice==1:
                print("Add a new player details... ")
                self.add_player()
            elif choice==2:
                print("Read all player details...")
                self.view_all_players()
            elif choice==3:
                print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
                print('Thank You for Using Visitor App')
                print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
                break
            else:
                print("Invalid Menu Option")

    def add_player(self):
        # 1. Create an Empty Sportsman object
        sportsman=Sportsmen()
        # 2. Take input 
        sportsman.input_player_details()
        # 3. Save sportsman in file
        sportsman.serial_no= self.file_helper.lines_in_file()
        self.file_helper.write_in_file(content=str(sportsman))


    def view_all_players(self):
        self.file_helper.read_file()