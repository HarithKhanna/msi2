#one_way_flight_booking=set{}
#one_way_flight_booking=dict{}
#one_way_flight_booking=list()
#one_way_flight_booking=tuple()
#one_way_flight_booking={}

one_way_flight_booking={
    'From' : 'New Delhi',
    'To' : 'Bengaluru',
    'Travellers' : 2,
    'Travel Date' : '25 June 2025'
}

one_way_flight_booking['Return Date'] = '29 June 2025'
one_way_flight_booking['Travel Class']='Economy'


print(one_way_flight_booking, type(one_way_flight_booking), id(one_way_flight_booking))

