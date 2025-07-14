""" 
    OOPS
            Has-A relationship between objects 
        -----------------------------------------------------------------
            Spotify- Music Streaming App
        -----------------------------------------------------------------
            1 User has 1 Liked Songs Playlist      |     1 to 1
            1 Artist has many Songs                |     1 to many
        -----------------------------------------------------------------
            Many Users listen to many Artists      |     many to many
            Many Artists have many Songs           |     many to many
        -----------------------------------------------------------------

            Object    | Attributes i.e. data associated with object
        -----------------------------------------------------------------
            User      | name, UserName, age, gender, phone, email, city
            Artist    | Name, photos, songs, MonthlyListeners, PopularList, Albums
            Songs     | Name, Artists, Duration, video, ProductionHouse
"""

class User:

    def __init__(self, name, UserName, age, gender, phone, email, city):
        self.name=name
        self.UserName=UserName
        self.age=age
        self.gender=gender
        self.phone=phone
        self.email=email
        self.city=city

    def show(self):
        print("---------------------------------")