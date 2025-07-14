# List of months
list_of_months = ['jan','feb','mar','apr','may','june','july','aug','sep','oct','nov','dec']

# how to create dictionary with list, having keys as element of list 
college_attendance={}.fromkeys(list_of_months, 100)
# print('college_attendance: ')
# print(college_attendance)

# college_attendance['jan'] -= 5
# print(college_attendance)

my_data={
    101:'John',
    201:'Jennie',
    501:'Sia',
    99:'Joe',
    25:'Kim',
    201:'Anna',
    21:'Joe'
}

class_dict={}.fromkeys(my_data.keys(), college_attendance)
# print("class_dict: ")
# print(class_dict)

items=list(class_dict.items())

print("Printing items....")
for item in class_dict.items():
    print(item)
    # print(item[0], item[1])
    print("~~~~~~~~~~~~~~~~~~~~~~~~")