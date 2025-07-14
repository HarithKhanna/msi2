class Car_Queue:

    def __init__(self):
        self.head=None
        self.tail=None
        self.size=0

    def enqueue(self,Car):
        self.size +=1 
        if self.head==None:
            self.head=Car
            self.tail=Car
        else:
            self.tail.next=Car
            Car.prev=self.tail
            self.head.prev=Car
            Car.next=self.head
            self.tail=Car

    def iterate(self):
            Car= self.head
            print(Car)
            while Car.next != self.head:
                Car=Car.next
                print(Car)

    def dequeue(self):
        self.head=self.head.next
        self.tail.next=self.head
        self.head.prev=self.tail
        
        self.size -= 1
        