"""
Requirements:
Mr. John is my client
He is running a restaurant
He wants to build an online food delivery system

In my application, user should be able to login.
They can select a restaurant
They can view its menu.
Add dishes to cart and then place an order

"""

"""
Requirements:
Spotify

1. Identify the object, i.e. Think of object
User- name, UserName, age, gender, phone, email, city
Artists- Name, photos, songs, MonthlyListeners, PopularList, Albums
Song- Name, Artists, Duration, video, ProductionHouse
Playlists- PlaylistName, OwnerName, songs, NumberOfSongs

"""

# 2. Create class for the object
# 

class User:

    # In python, __init__ is constructor and it remains in all the classes 
    # self in an input to __init__ (i.e. an argument)
    # Use propr indentation (tab space after : )
    # self is a reference variable 

    def __init__(self):
        print('Constructor Executed')
        print('self: ', self, type(self), id(self))

class Artists:
    def __init__(self,Name='Na', Photos='NA', Songs='NA', MonthlyListeners='NA', PopularList='NA', Albums='NA'):
        print('Constructor Executed')
        print('self: ', self, type(self), id(self))
        self.Name=Name
        self.Photos=Photos
        self.Songs=Songs
        self.MonthlyListeners=MonthlyListeners
        self.PopularList=PopularList
        self.Albums=Albums

class Song:
    def __init__(self,Name='Na', Artists='Na', Duration='Na', video='Na', ProductionHouse='Na'):
        print('Constructor Executed')
        print('self: ', self, type(self), id(self))
        self.Name=Name
        self.Artists=Artists
        self.Duration=Duration
        self.video=video
        self.ProductionHouse=ProductionHouse

class Playlists:
    def __init__(self, PlaylistName='Na', OwnerName='Na', songs='Na', NumberOfSongs='Na'):
        print('Constructor Executed')
        print('self: ', self, type(self), id(self))
        self.PlaylistName=PlaylistName
        self.OwnerName=OwnerName
        self.songs=songs
        self.NumberOfSongs=NumberOfSongs
   
# 3. Create object from class definition
# LHS - reference Variable. It will hold the hasshcode of object in memory (Stack Area)
# RHS- User(): creating an object in RAM (Heap area)

John= User()
print('John: ',John, type(John), id(John))
print('----------------------------')

# Reference Copy Operation
Johnnie= John

Fionna= User()
print('Fionna: ',Fionna, type(Fionna), id(Fionna))
print('----------------------------')

print('Data in the object Referred by john')
print(vars(John))
print('----------------------------')

Talwiinder= Artists('Talwiinder', 'Random Clicks |--//\\--|', ['Unforgettable', 'Dhundhala', 'Someone Like Me'], '56.4 Lakhs', ['Haseen', 'Khayal', 'Nasha'], ['Nakhre', 'Flowers', 'Haseen', 'Gaani'])
print('----------------------------')

Unforgettable= Song('Unforgettable','Talwiinder','3:32','Talwiinder Productions')
print('----------------------------')

John_Playlist= Playlists('Liked Songs', 'John', ['Nasha', 'At Peace', 'Sao Paolo', 'Someone Like Me',"-------------"],100)
print('----------------------------')

# Write data in object 
# name, UserName, age, gender, phone, email, city
John.Name= 'John'
John.UserName= 'john123'
John.Age= '20'
John.Gender= 'Male'
John.Phone= '+91 87738 83790'
John.Email= 'john.s12@gmail.com'
John.City= 'Ludhiana'

print('Data in the object Referred by John')
print(vars(John))
print('----------------------------')

Fionna.Name= 'Fionna'
Fionna.UserName= 'FionnaF98'
Fionna.Age= '24'
Fionna.Gender= 'Female'
Fionna.Phone= '+91 87738 13124'
Fionna.Email= 'fionna221flynn@gmail.com'
Fionna.City= 'Patiala'

print('Data in the object Referred by Fionna')
print(vars(Fionna))
print('----------------------------')


print('Data in the object Referred by Talwiinder ')
print(vars(Talwiinder))
print('----------------------------')

print('Data in the object Referred by Unforgettable ')
print(vars(Unforgettable))
print('----------------------------')

print('Data in the object Referred by John_Playlist ')
print(vars(John_Playlist))
print('----------------------------')

# Delete Attribute Operation
# del John.Email

# Delete Object
# del John