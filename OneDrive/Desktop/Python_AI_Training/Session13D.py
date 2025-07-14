class flight:

    def __init__(self,carrier,flight_code,source,destination,departure,arrival,duration,fare):
        self.carrier=carrier
        self.flight_code=flight_code
        self.source=source
        self.destination=destination
        self.departure=departure
        self.arrival=arrival
        self.duration=duration
        self.fare=fare
        self.next=None
        self.prev=None
    
    def show(self):
        print("~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~",self.flight_code,"~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~")
        print('carrier: ',self.carrier)
        print('source: ',self.source, ' , destination: ',self.destination)
        print('departure: ',self.departure,' , arrival: ',self.arrival)
        print('duration: ',self.duration)
        print('fare: \u20b9',self.fare)
        print("^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^")  

