"""
def add(n1,n2,n3):
    result = n1+n2+n3
    print('result: ',result)

"""    

# *arg(name kuch bhi,arg etc.) : multiple arguments
# In python, if you redefine a function
# it overwrites old definition 
# i.e. it will create a new function
# *ards -> receiving input as tuple
def add(*args):
    print(args)
    print(type(args))
    print(sum(args))

add(10,20,30)
add(10,20,30,40)
add(10,20,30,40,50)

def multiply(**kwargs):
    print(kwargs)
    print(type(kwargs))
    print(id(kwargs))

multiply(a=10,b=20,c=30)

def register_user(**user):
    print(user)

register_user(name='Harith',email='hkhanna_be23@thapar.edu',gender='Male')

def fun(*args,**kwargs):
    print(args)
    print(kwargs)

fun(10,20,30, name='John', age=20, email='john@example.com')