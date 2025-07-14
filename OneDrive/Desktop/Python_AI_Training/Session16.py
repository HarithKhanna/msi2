"""
    Single Value Containers (which can hold only 1 value)
    
    Mutli Value Containers
    objects -> tuple, list, string
    storage of data is sequential or linear 

    storage of data in non-sequential or non linear 
    set 
    dictionary

    Properties:
    1. Indexing
    2. Negative indexing
    3. Slicing
    4. Concatenation
    5. Multiplicity
    
    6. Membership Testing 

"""

#List
my_data=[10,20,30]
print('my_data[0]: ',my_data[0])

# List of Lists
# 2-D List
numbers=[
    [10,20,30],
    [40,50,60],
    [70,80,90]
]

print('numbers[0]: ',numbers[0])
print('numbers[0][2]: ',numbers[0][2])   

# List of List of Lists
# 3-D List
large_data=[
                [
                    [10,20,30],
                    [40,50,60],
                    [70,80,90]
                ],          
                [           
                    [10,20,30],
                    [40,50,60],
                    [70,80,90]
                ]
            ]          

print('large_data[0][1][2]: ',large_data[0][1][2])

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print()

# name= "John's Cafe"
# name= 'John\'s Cafe'

message= """This is awesome
Welcome to John's Cafe
    You get happiness with good food"""

print('Message: ')
print(message)

print('Length of message: ',len(message))

print('message[1]: ',message[1])
print('message[-4]: ',message[-4])

print('message[len(message)-1]: ',message[len(message)-1])
print('message[-len(message)]: ',message[-len(message)])

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print()

# 3. Slicing 

data=list(range(10,101,10))
print("Data: ",data)

print(data[0 : 3]) # pickup elements starting from 0 till 2, i.e. less than 3 
print(data[3 : 7]) # from 3 to 6
print(data[5 :  ]) # from 5 till end
print(data[  : 4]) # from start to 3

print(data[-5 : -2])
print(data[  : -5]) 

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print()

email = 'john@example.com'
name=email[0:4]
domain=email[5:]

print('name: ',name)
print('domain: ',domain)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print()

# Concatenation
data1= [10,20,30] # or tuple ()
data2= [40,50,60]

data3= data1 + data2
print("data3: ",data3)

str1='Hello '
str2='World'
str3=str1+str2
print(str3)

# Multiplicity
data4= data1 * 3
print('Data4: ',data4)

print(str1*3)

# Membership Testing
print("10 in data1: ",10 in data1)
print("exam in email: ",'exam' in email)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print()

# set
data_set={10,20,30,40,50,60}

# dictionary
student={
    'roll_number':1,
    'name':'John',
    'age':20,
    'gender':'male',
    'address':'redwood shores'
}

print(10 in data_set)
print('name' in student)
print('John' in student) # membership testing works only on keys in dictionary