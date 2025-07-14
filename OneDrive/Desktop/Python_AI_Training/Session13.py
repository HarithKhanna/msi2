"""
    Sorting Algorithms
    Bubble Sort
    [50,40,30,20,10]                                                    
    outer: 0,1,2,3
    
    outer:0
    -------------------------------
    inner: 0,1,2,3
    inner: 0. 50>40, swap 40,50,30,20,10
    inner: 1. 50>30, swap 40,30,50,20,10
    inner: 2. 50>20, swap 40,30,20,50,10
    inner: 3. 50>10, swap 40,30,20,10,50

    
    outer:1
    --------------------------
    inner: 0,1,2
    inner: 0. 40>30,  swap 30,40,20,10,50
    inner: 1. 40>20, swap 30,20,40,10,50
    inner: 2. 40>10, swap 30,20,10,40,50

    
    outer:2
    ---------------------
    inner:0,1

    inner: 0. 30>20, swap 20,30,10,40,50
    inner: 1. 30>10, swap  20,10,30,40,50

    
    outer:3
    -----------------------
    inner:0
    0. 20>10,  swap 10,20,30,40,50 

    >>>>>SORTED<<<<<< 

"""

numbers=[50,40,30,20,10]  

for comparison in range(len(numbers)-1):
    for index in range(len(numbers)-comparison-1):
        if numbers[index]>numbers[index+1]:
            temp=numbers[index]
            numbers[index]=numbers[index+1]
            numbers[index+1]=temp

print(numbers)