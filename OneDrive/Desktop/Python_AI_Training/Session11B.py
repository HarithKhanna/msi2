from Session11 import Song
from Session11A import Playlist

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

song4 = Song(
                track='Track 4',
                artists='Ted',
                album='album11',
                duration=6.13
            )

song5 = Song(
                track='Track 5',
                artists='Ron',
                album='album7',
                duration=2.57
            )


songs_playlist=Playlist()
songs_playlist.add(song=song1)
songs_playlist.add(song=song2)
songs_playlist.add(song=song3)
songs_playlist.add(song=song4)
songs_playlist.add(song=song5)


print(vars(songs_playlist))
# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# print(vars(song1.prev))
# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# print(vars(song2.prev))
# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# print(vars(song3.prev))
# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# print(vars(song1.next))
# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# print(vars(song2.next))
# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# print(vars(song3.next))
# print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
songs_playlist.iterate_forward()
songs_playlist.iterate_backward()
