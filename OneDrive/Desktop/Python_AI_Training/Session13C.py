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
    
    def show(self):
        print("~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~",self.flight_code,"~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~")
        print('carrier: ',self.carrier)
        print('source: ',self.source, 'destination: ',self.destination)
        print('departure: ',self.departure, 'arrival: ',self.arrival)
        print('duration: ',self.duration)
        print('fare: \u20b9',self.fare)
        print("^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^")        

flight1=flight(
                    carrier='indigo',
                    flight_code='6e642',
                    source='chandigarh',
                    destination='mumbai',
                    departure='05:50',
                    arrival='08:20',
                    duration=2.3,
                    fare=6499
              )

flight2=flight(
                    carrier='air india',
                    flight_code='ai2660',
                    source='chandigarh',
                    destination='mumbai',
                    departure='17:50',
                    arrival='20:45',
                    duration=2.55,
                    fare=7260
              )

flight3=flight(
                    carrier='indigo',
                    flight_code='6e5234',
                    source='chandigarh',
                    destination='mumbai',
                    departure='16:30',
                    arrival='19:05',
                    duration=2.35,
                    fare=7649
              )

flight4=flight(
                    carrier='air india',
                    flight_code='ai522',
                    source='chandigarh',
                    destination='bengaluru',
                    departure='16:30',
                    arrival='19:30',
                    duration=3,
                    fare=8056
              )

flight5=flight(
                    carrier='indigo',
                    flight_code='6e6634',
                    source='chandigarh',
                    destination='bengaluru',
                    departure='08:25',
                    arrival='11:30',
                    duration=3.05,
                    fare=9282
              )

flights=[flight1,flight2,flight3,flight4,flight5]

for outer in range(len(flights)):
    for inner in range(len(flights)-outer-1):
        if flights[inner].duration>flights[inner+1].duration:
            temp=flights[inner]
            flights[inner]=flights[inner+1]
            flights[inner+1]=temp

for index in range(len(flights)):
    flights[index].show()