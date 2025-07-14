class Message_list: 

    def __init__(self):
        self.head=None
        self.tail=None
        self.size=0
    
    def add(self,message):
        self.size += 1
        if self.head==None:
            self.head=message
            self.tail=message
        else:
            self.tail.next=message
            message.prev=self.tail
            self.tail=message
        
    def iterate(self,direction=0):
        if direction==0:
            message=self.head
            message.show()
            while message.next != None:
                message=message.next
                message.show()
        
        elif direction==-1:
            message=self.tail
            message.show()
            while message.prev != None:
                message=message.prev
                message.show()