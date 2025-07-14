names=["John","Jennie","Jim"]

followers=names

print('Names: ')
print(names, type(names), id(names))
print()

print('Followers: ')
print(followers, type(followers), id(followers))
print()

names[1]='George'
names=['Leo','George','Ben']

print('Names now: ')
print(names, type(names), id(names))
print()

print('Followers now: ')
print(followers, type(followers), id(followers))
print()

print(names[1], type(names[1]), id(names[1]))
print()

print(followers[1], type(followers[1]), id(followers[1]))
print()