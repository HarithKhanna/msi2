"""
    1. Song: track, artists, album, duration 
"""

class Song: 

    def __init__(self, track, artists, album, duration):
        self.track=track
        self.artists=artists
        self.album=album
        self.duration=duration
        self.next=None
        self.prev=None

    def show(self):
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("Track: ",self.track)
        print("Artists: ",self.artists)
        print("Album: ",self.album)
        print("Duration: ",self.duration)
        print("--------------------------------")

song1 = Song(
                track='Track 1',
                artists='John',
                album='album1',
                duration=4.21
            )

song2 = Song(
                track='Track 2',
                artists='Harry, Jenny',
                album='album3',
                duration=3.57
            )

song3 = Song(
                track='Track 3',
                artists='Jack',
                album='album2',
                duration=5.01
            )


#Linking of objects with each other in next and previous form
#Hard Code
song1.next=song2
song2.next=song3
song3.next=song1

song1.prev=song3
song2.prev=song1
song3.prev=song2

song1.show()
song2.show()
song3.show()