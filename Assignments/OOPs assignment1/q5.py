# Product Inventory
# Create a class Product with fields: productId, name, quantity, price.
# Use setters to assign values. Add a method to calculate total value (quantity * price).

class Product_Inventroy:
    def __init__(self,productId,name,quantity,price):
        self.__productId=productId
        self.__name=name
        self.__quantity=quantity
        self.__price=price
        

    def set_productId(self,productId):
        self.__productId=productId

    def set_name(self,name):
        self.__name=name

    def set_quantity(self,quantity):
        self.__quantity=quantity

    def set_price(self,price):
        self.__price=price

    def calculat_total(self):
        total=self.__price * self.__quantity
        return total
p1=Product_Inventroy(1,'chips',10,20)
print(f'Total Value of product is {p1.calculat_total()}')




        