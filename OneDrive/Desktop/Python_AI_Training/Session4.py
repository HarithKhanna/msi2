#List supports duplicates 
followers=['jim','jennie','john','jack','joe','jennie']
print('followers:')
print(followers, type(followers), id(followers))
print()

for name in followers:
    print(name)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

#Set 
#Supports uniqueness
#It wont work on indexing technique, It uses hashing
#Hence, the output will be unordered because of hashing 
followers={'jim','jennie','john','jack','joe','jennie'}
print('followers now:')
print(followers, type(followers), id(followers))
print()

fiona_followers={'sia','kim','joe','jennie'}

print("fiona_followers")
print(fiona_followers, type(fiona_followers), id(fiona_followers))
print()

#mutual_followers=followers.intersection(fiona_followers)
mutual_followers= followers & fiona_followers
print("mutual_followers")
print(mutual_followers, type(mutual_followers), id(mutual_followers))
print()

#You can always reas all the elements, but cannot capture single elments from the set 
#as indexing is not allowed 
#print(fiona_followers[0]) -> Error

#for Loop: Enhanced version of For Loop, for each loop
for name in fiona_followers:
    print(name)
print()

