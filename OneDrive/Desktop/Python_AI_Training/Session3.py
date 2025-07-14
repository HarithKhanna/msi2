#Muti Value Container-Mutable -> LIST
names=["John","Jennie","Jim"]
print('Names: ')
print(names, type(names), id(names))
print()

#Reference Copy Operation
followers=names
print('Followers: ')
print(followers, type(followers), id(followers))
print()

print('Second Element: ')
print(names[1], type(names[1]), id(names[1]))
print()

followers[1]="George"
print('Followers now: ')
print(followers, type(followers), id(followers))
print()

print('Names now: ')
print(names, type(names), id(names))
print()

print('Second Element: ')
print(names[1], type(names[1]), id(names[1]))
print()