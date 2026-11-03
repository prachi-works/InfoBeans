# 6. Shopping Cart and Checkout
# Intermediate
# Concepts: Loops, conditions, functions, lists, dictionaries
# Requirements
# •	Store products and prices.
# •	Allow customers to add items and quantities.
# •	Calculate item-wise and total costs.
# •	Apply discounts based on purchase value.
# •	Generate a final bill.
# Bonus: Implement removing an item and checking product availability.
# Store products and prices
products = {
    'Apple': 30,
    'Banana': 10,
    'Lip Gloss': 60,
    'Bracelete': 100,
    'Jeans': 500,
    'Cookies': 50,
    'Bread': 30
}

# Empty shopping cart
cart = {}


# Function to calculate total
def calculate_total(cart, products):
    total = 0

    for item in cart:
        price = products[item]
        quantity = cart[item]

        item_cost = price * quantity

        print(item, '-', price, '*', quantity, '=', item_cost)

        total = total + item_cost

    return total


# Function to calculate discount
def calculate_discount(total):
    if total >= 500:
        return total * 0.10
    else:
        return 0


# Add products to cart
while True:

    item = input("\nEnter product name (or 'done' to finish): ")
    item = item.strip().title()

    if item == 'Done':
        break

    if item in products:

        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Enter a valid quantity!")

        else:
            if item in cart:
                cart[item] = cart[item] + quantity
            else:
                cart[item] = quantity

            print(item, "added to cart!")

    else:
        print("Product not found!")


# Generate final bill
print("\n------ Final Bill ------")

if len(cart) == 0:
    print("Your cart is empty.")

else:
    total = calculate_total(cart, products)

    discount = calculate_discount(total)

    final_bill = total - discount

    print("------------------------")
    print("Total Amount: Rs.", total)
    print("Discount: Rs.", discount)
    print("Final Bill: Rs.", final_bill)

    print("Thank you for shopping!")
