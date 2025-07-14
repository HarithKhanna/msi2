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


for outer in range(len(flights)-1):
    for inner in range(len(flights)-outer-1):
        if flights[inner]['fare']>flights[inner+1]['fare']:
            temp=flights[inner]
            flights[inner]=flights[inner+1]
            flights[inner+1]=temp
    
print(flights)
