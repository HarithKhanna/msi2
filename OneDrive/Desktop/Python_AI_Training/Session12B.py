flight1={
    'carrier':'indigo',
    'flight code':'6e642',
    'from':'chandigarh',
    'to':'mumbai',
    'departue':'05:50',
    'arrival':'08:20',
    'duration':2.3,
    'fare':6499
}

flight2={
    'carrier':'air india',
    'flight code':'ai2660',
    'from':'chandigarh',
    'to':'mumbai',
    'departue':'17:50',
    'arrival':'20:45',
    'duration':2.55,
    'fare':7260
}

flight3={
    'carrier':'indigo',
    'flight code':'6e5234',
    'from':'chandigarh',
    'to':'mumbai',
    'departue':'16:30',
    'arrival':'19:05',
    'duration':2.35,
    'fare':7649
}

flight4={
    'carrier':'air india',
    'flight code':'ai522',
    'from':'chandigarh',
    'to':'bengaluru',
    'departue':'16:30',
    'arrival':'19:30',
    'duration':3,
    'fare':8056
}

flight5={
    'carrier':'indigo',
    'flight code':'6e6634',
    'from':'chandigarh',
    'to':'bengaluru',
    'departue':'08:25',
    'arrival':'11:30',
    'duration':3.05,
    'fare':9282
}

flights=[flight1,flight2,flight3,flight4,flight5]

# for index in range(len(flights)):
#     print(flights[index])

# source=input("Enter source location: ")
# destination=input("Enter destination location: ")
# 
# for index in range(len(flights)):
#     if flights[index]['from']==source and flights[index]['to']==destination:
#         print(flights[index])


def search(data=[],code=input("Enter the flight code you want to search: ")):
    flag=0
    for index in range(len(flights)):
        if flights[index]['flight code']== code:
            print(flights[index])
            flag=1
            break
    
    if flag == 0:
        print("Flight not found")

search(flights)