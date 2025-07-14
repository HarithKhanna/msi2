def sort(data, low_to_high=0):

    if low_to_high==0:
        for outer in range(len(data)-1):
            for inner in range(len(data)-outer-1):
                if data[inner]>data[inner+1]:
                    temp=data[inner]
                    data[inner]=data[inner+1]
                    data[inner+1]=temp
    
    else:
        for outer in range(len(data)-1):
            for inner in range(len(data)-outer-1):
                if data[inner]<data[inner+1]:
                    temp=data[inner]
                    data[inner]=data[inner+1]
                    data[inner+1]=temp


numbers=[10,30,70,50,40,20,80]
sort(data=numbers,low_to_high=0)
print(numbers)

sort(data=numbers,low_to_high=-1)
print(numbers)

