flight_booking={
    'From' : input("Enter starting location: "),
    'To' : input('Enter destination: '),
    'Travelers' : int(input("Enter number of travelers: ")),
    'Feedback' : float(input("Enter feedback(1-5): "))
}

print(flight_booking, type(flight_booking))