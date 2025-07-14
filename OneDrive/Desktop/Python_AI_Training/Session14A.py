class Car_lists:

    def __init__(self):
        self.head=None
        self.tail=None
        self.size=0

    def add(self,Car):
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

    def iterate(self,direction=0):
        if direction==0: 
            Car= self.head
            print(Car)
            while Car.next != self.head:
                Car=Car.next
                print(Car)
        elif direction==-1:
            Car=self.tail
            print(Car)
            while Car.prev != self.tail:
                Car=Car.prev
                print(Car)

    def delete(self,name=None):
        current=self.head
        while current.next != self.head:
            if current.name==name:
                break
            else:
                current=current.next
        
        previous=current.prev
        previous.next=current.next
        current.next.prev=previous
        
        self.size -= 1

        del current

    def delete_head(self):
        self.head=self.head.next
        self.tail.next=self.head
        self.head.prev=self.tail
        
        self.size -= 1


    def delete_tail(self):
        self.tail=self.tail.prev
        self.tail.next=self.head
        self.head.prev=self.tail

        self.size -= 1


    def add_in_front(self,Car):
        self.size += 1
        if self.head==None:
            self.head=Car
            self.tail=Car
        else:
            self.tail.next=Car
            self.head.prev=Car
            Car.next=self.head
            Car.prev=self.tail
            self.head=Car

    def add_in_between(self,Car,position):
        count=1
        current=self.head
        for index in range(self.size):
            count += 1
            if count < position:
                current=current.next
            elif count==position:
                break

        Car.next=current.next
        current.next.prev=Car
        current.next=Car
        Car.prev=current
        self.size += 1
          