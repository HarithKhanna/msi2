bricks_by_customer= int(input("Enter number of bricks: "))
print("Wall must be constructed with", bricks_by_customer, 'bricks')

total_bricks=0
flag='const'
last_number_of_bricks=0

for brick in range(1,bricks_by_customer+1):
    john_bricks= brick
    total_bricks+= john_bricks
    #print('john_bricks', john_bricks)
    #print('total_bricks',total_bricks)

    if total_bricks > bricks_by_customer:
        last_number_of_bricks=total_bricks-john_bricks
        flag='john'
        break

    jack_bricks = john_bricks*2
    total_bricks+= jack_bricks
    #print('jack_bricks',jack_bricks)
    #print('total_bricks',total_bricks)

    if total_bricks > bricks_by_customer:
        last_number_of_bricks=total_bricks-jack_bricks
        flag='jack'
        break
        

#print('total_bricks',total_bricks)
print('Last brick planted by',flag)
print('Last number of brick(s)',last_number_of_bricks)
print('brick(s) planted by', flag, bricks_by_customer-last_number_of_bricks)