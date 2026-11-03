# Mobile Phone Store
# Create a class Mobile with fields: brand, model, price.
# Use setters to set values. Create a method to check if phone is affordable (price < 20000).
class Mobile:

    def __init__(self,brand,model,price):
        self.__brand=brand
        self.__model=model
        self.__price=price

    def set_brand(self,brand):
        self.__brand=brand

    def set_model(self,model):
        self.__model=model

    def set_price(self,price):
        self.__price=price

    def affordable(self):
        if self.__price<20000:
            return True
        else:
            return False
    
m1=Mobile('new',2020,30000)
print(f'Phone is Affordable or not(T/F) : {m1.affordable()}')   