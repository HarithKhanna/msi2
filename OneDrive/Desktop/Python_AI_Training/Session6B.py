numbers=[10,17,23,45,9,12]
ipl_scores=[111,210,120,97,56,32]
product_prices=[100,50,77,80,12,99,20,200,76,55]

lists=[numbers,ipl_scores,product_prices]

for list1 in lists:
    max_number=lists[0]
    for index in range(1,len(lists)):
        if lists[index]>max_number:
            max_number=lists[index]
    print(lists, 'max is: ',max_number)
