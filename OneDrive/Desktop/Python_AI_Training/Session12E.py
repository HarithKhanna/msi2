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

    def search_by_code(self, flight_code):
        
        flag = False

        flight = self.head
        
        if flight.flight_code == flight_code:
            print('Flight Code Matched. Flight Found..')
            flight.show()
            flag = True
            return
        else:
            while flight.next != self.head:
                flight = flight.next
                
                if flight.flight_code == flight_code:
                    print('Flight Code Matched. Flight Found..')
                    flight.show()
                    flag = True
                    break
        
        if flag == False:
            print('No Flight Matching', flight_code, 'Found...')

    def filter_LL(self,source=input("Enter the source location: "),destination=input("Enter the destination location: ")):
        flight=self.head
        while flight.next != self.head:
            if flight.source==source and flight.destination==destination:
                flight.show()
            flight=flight.next    