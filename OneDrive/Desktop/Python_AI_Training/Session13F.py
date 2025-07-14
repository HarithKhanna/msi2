from Session13D import flight
from Session13E import flight_lists

flight4=flight(
                    carrier='indigo',
                    flight_code='6e642',
                    source='chandigarh',
                    destination='mumbai',
                    departure='05:50',
                    arrival='08:20',
                    duration=2.3,
                    fare=6499
              )

flight5=flight(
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

flight1=flight(
                    carrier='air india',
                    flight_code='ai522',
                    source='chandigarh',
                    destination='bengaluru',
                    departure='16:30',
                    arrival='19:30',
                    duration=3,
                    fare=8056
              )

flight2=flight(
                    carrier='indigo',
                    flight_code='6e6634',
                    source='chandigarh',
                    destination='bengaluru',
                    departure='08:25',
                    arrival='11:30',
                    duration=3.05,
                    fare=9282
              )

flights=flight_lists()
flights.add(flight=flight1)
flights.add(flight=flight2)
flights.add(flight=flight3)
flights.add(flight=flight4)
flights.add(flight=flight5)

#flights.iterate()
#print("-------------------------------------")

flights.sort()

flights.iterate()
print("-------------------------------------")