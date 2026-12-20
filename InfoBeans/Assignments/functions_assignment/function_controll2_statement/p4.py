# 4. Restaurant Billing System
# Beginner–Intermediate
# Concepts: Loops, conditions, functions
# Requirements
# •	Display a menu with item prices.
# •	Let customers select items and quantities.
# •	Calculate the running bill.
# •	Apply discounts based on the bill amount.
# •	Calculate the final bill, including tax.
# Bonus: Add coupon codes and repeat-order functionality.
def calculate_item_total(price,quantity):
    return price * quantity

def calculate_discount(bill):
    if bill>=500:
        return bill*0.10
    else:
        return 0

def calculate_cupon_discount(amount,cupon_code):
    if cupon_code=='SAVE10':
        return amount*0.10
    elif cupon_code=='FLAT50' and amount>=500:
        return 50
    else:
        return ()

def calculate_tax(amount):
    return amount*0.05

bill=0
while True:
    print('\n--------Restuarant Menu---------')
    print('1.Pizza-Rs. 200')
    print('2.Burger-Rs. 120')
    print('3.Pasta-Rs. 150')
    print('4.Sandwich-RS. 80')
    print('5. Checkout')

    choice=input('enter your choice:')
    if choice=='5':
        break
    elif choice=='1':
        item='Pizza'
        price=200 
    elif choice=='2':
        item='Burger'
        price=120
    elif choice=='3':
        item=='Pasta'
        price=150
    elif choice=='4':
        item='Sandwich'
        price=80

    else:
        print('Invalid choice! Please select 1 to 5.')
        continue

    quantity=int(input('enter the quantity'))
    if quantity <=0:
        print('Invalid quantity! Enter a quantity greater than 0.')
        continue
    item_total=calculate_item_total(price,quantity)
    bill=bill+item_total
    print("Item:", item)
    print("Quantity:", quantity)
    print("Item total: Rs.", item_total) 
    print("Running bill: Rs.", bill)
print("\n--------- Final Bill ---------")

if bill == 0:
    print("No items ordered.")
else:
    print("Original Bill: Rs.", bill)

discount = calculate_discount(bill)
amount_after_discount = bill - discount

print("Regular Discount: Rs.", round(discount, 2))

coupon_code = input(
    "Enter coupon code (SAVE10 / FLAT50), or press Enter to skip: "
).strip().upper()

coupon_discount = calculate_cupon_discount(
    amount_after_discount, coupon_code
)

final_amount = amount_after_discount - coupon_discount

tax = calculate_tax(final_amount)

final_bill = final_amount + tax

print("Coupon Discount: Rs.", round(coupon_discount, 2))
print("Amount after Discounts: Rs.", round(final_amount, 2))
print("Tax (5%): Rs.", round(tax, 2))
print("--------------------------------")
print("Final Bill: Rs.", round(final_bill, 2))
print("Thank you! Visit Again.")
