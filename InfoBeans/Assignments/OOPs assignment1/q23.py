# 13. Write a Java program to create a class called "Inventory" with a collection of products and methods to add and remove products, and to check for low inventory.
class Inventory:
    def __init__(self,products):
        self.__products=products

    def add_products(self,product,quantity):
        self.__products[product]=quantity
        print('Product added successfully')

    def remove_product(self,product):
        if product in self.__products:
            del self.__products[product]
            print('Product removed successfuly')
        else:
            print('Product not found')

    def check_lowinventory(self):
        for product,quantity in self.__products.items():
            if quantity < 5:
                print(product,'has low inventory:',quantity)

i1=Inventory({
    'laptop':20,
    'chips':3,
    'Pizza':4
})
i1.add_products('mobile',5)
i1.remove_product('chips')
i1.check_lowinventory()
    
