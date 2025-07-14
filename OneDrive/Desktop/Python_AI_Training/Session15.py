class Car_Stack:

    def __init__(self):
        self.head=None
        self.tail=None
        self.size=0

    def push(self,Car):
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
            Car=self.tail
            print(Car)
            while Car.prev != self.tail:
                Car=Car.prev
                print(Car)

    def pop(self):
        self.tail=self.tail.prev
        self.tail.next=self.head
        self.head.prev=self.tail

        self.size -= 1