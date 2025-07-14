def search(data=[],element=None):

    flag=False
    for index in range(len(data)):
        if data[index]==element:
            print(element, 'found at index: ',index)
            flag=True
            break
         
    if flag==False:
        print("Element ",element,' not found')

data=[10,20,30,40,50]
names=['john','jennie','anna','kim','ben']

search(data,int(input("Enter number to search: ")))
search(names,'john')
search(names,'ron')