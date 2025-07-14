"""
    Search
    Linear search
    1.Simple List
    2.List of dictionaries
    3.List of objects
    4.Our Linked List
"""

data=[10,20,30,40,50]
names=['john','jennie','anna','kim','ben']

number=int(input("Enter number you want to search: "))

flag=False
for index in range(len(data)):
    if data[index]==number:
        print(number,"found at index: ",index)
        flag=True
        break

if flag==False:
    print("Number not found")

name=input("Enter the name to search:")
index=0
found=0

while index<len(names):
    if names[index] == name:
        print(name,'found at index: ',index)
        found=1
        break
    else:
        index += 1

if found == 0:
    print("Name not found")

