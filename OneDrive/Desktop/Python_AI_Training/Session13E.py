class flight_lists:

    def __init__(self):
        self.head=None
        self.tail=None
        self.size=0

    def add(self,flight):
        self.size +=1 
        if self.head==None:
            self.head=flight
            self.tail=flight
        else:
            self.tail.next=flight
            flight.prev=self.tail
            self.head.prev=flight
            flight.next=self.head
            self.tail=flight

    def iterate(self,direction=0):
        if direction==0:
            flight= self.head
            flight.show()
            while flight.next != self.head:
                flight=flight.next
                flight.show()
        elif direction==-1:
            flight=self.tail
            flight.show()
            while flight.prev != self.tail:
                flight=flight.prev
                flight.show()

    
    def sort(self,direction=0):


        if direction==0:
            for outer in range(self.size-1):
                current=self.head
                for _ in range(self.size-outer-1):
                    nextL=current.next
                    if current.fare > nextL.fare:
                        current.carrier, nextL.carrier = nextL.carrier, current.carrier
                        current.flight_code, nextL.flight_code = nextL.flight_code, current.flight_code
                        current.source, nextL.source = nextL.source, current.source
                        current.destination, nextL.destination = nextL.destination, current.destination
                        current.departure, nextL.departure = nextL.departure, current.departure
                        current.arrival, nextL.arrival = nextL.arrival, current.arrival
                        current.duration, nextL.duration = nextL.duration, current.duration
                        current.fare, nextL.fare = nextL.fare, current.fare
                    
                    current=current.next
                    nextL=nextL.next  


        # else:
        #     for outer in range(self.size-1):
        #         current=self.head
        #         for _ in range(self.size-outer-1):
        #             nextL=self.head.next
        #             if current.carrier < nextL.carrier:
        #                 
        #             current=nextL
        #             nextL=nextL.next                                