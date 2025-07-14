numbers=[10,17,23,45,9,12]
ipl_scores=[111,210,120,97,56,32]
product_prices=[100,50,77,80,12,99,20,200,76,55]

max_number=numbers[0]
for index in range(1,len(numbers)):
    if numbers[index]>max_number:
        max_number=numbers[index]

print('max_number:', max_number)

for index in range(0,len(ipl_scores)):
    if ipl_scores[index]>max_number:
        max_number=ipl_scores[index]

for index in range(0,len(product_prices)):
    if product_prices[index]>max_number:
        max_number=product_prices[index]

print('Maximum out of all the lists', max_number)