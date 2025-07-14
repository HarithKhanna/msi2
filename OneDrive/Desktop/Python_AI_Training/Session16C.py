# HW: Create a function, which takes input a list and return a list of reverse numbers
# HW: Create a function, which takes input a list and reverses numbers in the same list 

def reverse_list(given):
    print("List before reversing: ")
    print(given)

    length=len(given)
    
    for index in range(length//2):
        temp=given[index]
        given[index]=given[length-index-1]
        given[length-index-1]=temp
    
    print("Reversed numbers in the same list: ")
    print(given)
    print()

def reverse_new_list(given):
    print("List before reversing: ")
    print(given)
    
    length=len(given)
    new_list=[]
    
    for index in range(length):
        new_list.append(given[length-index-1])
    
    print("New list with reversed elements: ")
    print(new_list)
    print()
    
print()
list1=[10,20,30,40,50]
reverse_list(list1)
reverse_new_list(list1)

list2=['joe','jennie','fionna','harry','roger','ted']
reverse_list(list2)
reverse_new_list(list2)