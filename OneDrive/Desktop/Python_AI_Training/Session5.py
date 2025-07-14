"""
    zomato: 20% off 
        : min value of 300

    bingo: 50% off
        :min value of 250
        :max discount of 150
"""

promo_code=input("Enter promo code: ")
amount=float(input("Enter amount: "))

#ladder if else
if promo_code == 'zomato':
    if amount > 300:
        discount = 0.20 * amount
        bill_to_pay = amount - discount
        print("You got a discount \u20b9", discount)
        print("Your amount was \u20b9", amount)
        print("Please pay: \u20b9", bill_to_pay) 
    else:
        print("Please add items worth", (301-amount), 'more to get discount')

elif promo_code== 'bingo':
    if amount > 250:
        discount = 0.50 * amount
        if discount>150:
            discount=150
        bill_to_pay = amount - discount
        print("You got a discount \u20b9", discount)
        print("Your amount was \u20b9", amount)
        print("Please pay: \u20b9", bill_to_pay) 
    else:
        print("Please add items worth", (501-amount), 'more to get discount')

else:
    print("Invalid coupon code")
