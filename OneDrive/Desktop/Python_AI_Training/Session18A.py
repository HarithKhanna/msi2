"""
    Think of an object 
    Visitor: serial_no, date_time_stamp, name, phone, address, whom_to_meet, purpose
    Customer: name, phone, email, address, points
    Patient: name, phone, email, address, weight, height, bp_high, bp_low, sugar 

    Sportsmen= name, sport, country, league_team, popularity_index, networth, date_time_stamp
"""
import datetime

# Model using OOPS
class Sportsmen:

    def __init__(self, serial_no=None, name=None, sport=None, country=None, league_team=None, popularity_index=None, networth=None):
        self.serial_no=serial_no
        self.name=name
        self.sport=sport
        self.country=country
        self.league_team=league_team
        self.popularity_index=popularity_index
        self.networth=networth
        self.date_time_stamp=str(datetime.datetime.now())

    def input_player_details(self):
        self.name=input('Enter player name: ')
        self.sport=input('Enter player sport: ')
        self.country=input('Enter player country: ')
        self.league_team=input('Enter player league team: ')
        self.popularity_index=input('Enter player popularity index: ')
        self.networth=input('Enter player networth: ')

    def __str__(self):
        # CSV string 
        return '{},{},{},{},{},{},{},{}\n'.format(self.serial_no,self.name,self.sport,self.country,self.league_team,self.popularity_index,self.networth,self.date_time_stamp)