class Playlist:

    def __init__(self):
        self.head=None
        self.tail=None
        self.size=0

    def add(self,song):
        self.size +=1 
        if self.head==None:
            self.head=song
            self.tail=song
        else:
            self.tail.next=song
            song.prev=self.tail
            self.head.prev=song
            song.next=self.head
            self.tail=song

    def iterate_forward(self):
            song= self.head
            song.show()
            while song.next != self.head:
                song=song.next
                song.show()

    def iterate_backward(self):
        song=self.tail
        song.show()
        while song.prev != self.tail:
            song=song.prev
            song.show()

    def iterate(self,direction=0):
        if direction==0:
            song= self.head
            song.show()
            while song.next != self.head:
                song=song.next
                song.show()
        elif direction==-1:
            song=self.tail
            song.show()
            while song.prev != self.tail:
                song=song.prev
                song.show()