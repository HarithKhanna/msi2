#Functions - replacing loops
#recurssion- executing a function again and again
#execution must stop on sum condition 

def print_number(number):
    print(number)
    #if number < 10:
    #    print_number(number+1)
    if number > 1:
        print_number(number-1)

print_number(10) 